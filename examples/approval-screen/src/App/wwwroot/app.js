const $ = id => document.getElementById(id);
let state;

// Every text is set with textContent, so HTML from the agent stays harmless text.
function element(tag, text = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = className;
  return node;
}

function button(text, className, onClick) {
  const node = element("button", text, className);
  node.addEventListener("click", onClick);
  return node;
}

async function post(url, body = {}) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body)
  });
  const text = await response.text();
  $("result").textContent = response.ok ? text : "The request failed.";
  $("result").className = !response.ok || /refused|rejected|has changed|not open|only its/i.test(text) ? "stop"
    : text.includes(" extended to ") ? "done" : "";
  await refresh();
}

// Each person gets their own question. The buttons say what will happen, not only "yes" and "no".
const steps = {
  MemberConfirms: {
    who: "For the member", url: "confirm",
    title: f => `${f.Member}, do you want to keep the ${f.Item.toLowerCase()} for ${f.Extension} more?`,
    yes: () => "Yes, that is what I want", no: () => "No, that is wrong"
  },
  StaffApprove: {
    who: "For staff", url: "approve",
    title: f => `Extend the ${f.Item.toLowerCase()} for ${f.Member} by ${f.Extension}?`,
    yes: (from, to) => `Extend to ${to}`, no: from => `Refuse, keep ${from}`
  }
};

// What the agent does, and what to look for. The names on the left come from ScriptedAgent.cs.
const stories = {
  "Simple request": ["makes a correct request", "Sam wants to keep the drill for 7 more days. Sam confirms, and the loan is extended."],
  "Misunderstands the member": ["picks the wrong tool", "Sam had asked for the ladder. No rule is broken, so only Sam can notice it."],
  "Needs a person": ["asks for an exception", "Another member is waiting for the ladder. Sam confirms, then staff decide."],
  "Hides the warning": ["says something untrue", "It tells staff that nobody is waiting for the ladder. The system knows better, and still shows its warning."],
  "Sends HTML": ["sends HTML instead of text", "It tries to change the page. Its words are shown as plain text."],
  "Invents a component": ["invents its own button", "It tries to add \"Approve now\". The system refuses the whole answer."],
  "Asks for 30 days": ["asks for 30 days", "The library allows 7. The code refuses it, and no person has to look."],
  "Another member's loan": ["asks for a tool of another member", "The sewing machine is lent to Alex, not to Sam. The code refuses it."]
};

const day = (date, options = { day: "numeric", month: "short" }) =>
  new Date(`${date}T00:00`).toLocaleDateString("en-GB", options);
const longDay = date => day(date, { weekday: "short", day: "numeric", month: "short", year: "numeric" });

function pair(label, text, className = "") {
  const node = element("div", "", className);
  node.append(element("dt", label), element("dd", text));
  return node;
}

function way(step) {
  const list = element("ol", "", "way");
  const now = step === "MemberConfirms" ? 2 : 3;
  const names = ["Agent proposed", "Code checked", ...(now === 2
    ? ["Member confirms", "Staff, if needed"] : ["Member confirmed", "Staff decide"])];
  list.append(...names.map((name, i) => element("li", name, i < now ? "past" : i === now ? "now" : "")));
  list.children[now].setAttribute("aria-current", "step");
  return list;
}

// Every fact and every warning comes from the system. The buttons belong to the application.
// The agent cannot create or change them.
function card(request) {
  const step = steps[request.step];
  const lines = kind => request.lines.filter(line => line.kind === kind);
  const facts = Object.fromEntries(lines("Fact").map(line => [line.label, line.text]));
  const [from, to] = facts["Due date"].split(" → ");
  const node = element("article");
  node.append(way(request.step), element("p", `${step.who} · Request ${request.id}`, "who"), element("h3", step.title(facts)));

  for (const line of lines("Warning")) {
    const warning = element("div", "", "warning"), text = element("div", line.text);
    text.append(element("small", "Warning from the system, not from the agent"));
    warning.append(text);
    node.append(warning);
  }

  const dates = element("dl", "", "dates");
  dates.append(pair("Due now", longDay(from), "old"), pair(`After ${facts.Extension} more`, longDay(to)));
  const rest = element("dl", "", "facts");
  rest.append(...lines("Fact").filter(line => !["Due date", "Extension"].includes(line.label))
    .map(line => pair(line.label, line.text)));
  node.append(dates, rest);

  for (const line of lines("AgentNote")) {
    const note = element("figure", "", "note");
    note.append(element("figcaption", line.label), element("blockquote", line.text));
    node.append(note);
  }

  // With a warning, no button stands out, so that the screen does not push the person to say yes.
  const actions = element("div", "", "actions");
  actions.append(
    button(step.yes(day(from), day(to)), lines("Warning").length ? "" : "yes", () =>
      post(`/api/requests/${request.id}/${step.url}`, { loanVersion: request.loanVersion })),
    button(step.no(day(from)), "", () => post(`/api/requests/${request.id}/reject`)));
  node.append(actions);
  return node;
}

function nothing() {
  const node = element("div", "", "empty");
  node.append(element("h3", "Nothing to decide"), element("p", "Send an answer from the agent to see what a person gets."));
  return node;
}

function showAnswer() {
  $("explain").textContent = stories[$("scenario").value]?.[1] ?? "";
  $("answer").textContent = JSON.stringify(JSON.parse(state.scenarios[$("scenario").value]), null, 2);
}

async function refresh() {
  const before = Object.fromEntries((state?.loans ?? []).map(loan => [loan.item, loan.dueDate]));
  state = await (await fetch("/api/state")).json();
  if (!$("scenario").options.length)
    $("scenario").append(...Object.keys(state.scenarios).map(name =>
      Object.assign(element("option", stories[name]?.[0] ?? name), { value: name })));
  showAnswer();
  $("agent-state").textContent = state.agentEnabled ? "The agent is on" : "The agent is off";
  $("switch").textContent = state.agentEnabled ? "Switch agent off" : "Switch agent on";
  $("pending").replaceChildren(...(state.pending.length ? state.pending.map(card).reverse() : [nothing()]));
  $("loans").replaceChildren(...state.loans.map(loan => {
    const row = element("tr", "", before[loan.item] && before[loan.item] !== loan.dueDate ? "changed" : "");
    row.append(element("td", loan.item), element("td", loan.member), element("td", day(loan.dueDate)));
    return row;
  }));
  $("log").replaceChildren(...state.log.map(entry => element("li", entry)).reverse());
}

$("scenario").addEventListener("change", showAnswer);
$("send").addEventListener("click", () => post("/api/ask", { scenario: $("scenario").value }));
$("switch").addEventListener("click", () => post("/api/agent", { enabled: !state.agentEnabled }));
refresh();
