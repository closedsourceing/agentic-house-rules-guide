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
  await refresh();
}

const steps = {
  MemberConfirms: { title: "Sam, is this what you mean?", action: "Yes, that is right", url: "confirm" },
  StaffApprove: { title: "Staff: approve this exception?", action: "Approve", url: "approve" }
};

// The buttons belong to the application. The agent cannot create or change them.
function card(request) {
  const step = steps[request.step];
  const node = element("article");
  node.append(element("h3", `Request ${request.id}: ${step.title}`));
  for (const line of request.lines) {
    const row = element("div", "", `line ${line.kind.toLowerCase()}`);
    row.append(element("span", line.label, "label"), element("span", line.text));
    node.append(row);
  }
  const actions = element("div", "", "actions");
  actions.append(
    button(step.action, "primary", () =>
      post(`/api/requests/${request.id}/${step.url}`, { loanVersion: request.loanVersion })),
    button("No", "", () => post(`/api/requests/${request.id}/reject`)));
  node.append(actions);
  return node;
}

function showAnswer() {
  $("answer").textContent = JSON.stringify(JSON.parse(state.scenarios[$("scenario").value]), null, 2);
}

async function refresh() {
  state = await (await fetch("/api/state")).json();
  if (!$("scenario").options.length)
    $("scenario").append(...Object.keys(state.scenarios).map(name => element("option", name)));
  showAnswer();
  $("switch").textContent = state.agentEnabled ? "Switch agent off" : "Switch agent on";
  $("pending").replaceChildren(...(state.pending.length
    ? state.pending.map(card)
    : [element("p", "Nothing is waiting.", "empty")]));
  $("loans").replaceChildren(...state.loans.map(loan => {
    const row = element("tr");
    row.append(element("td", loan.item), element("td", loan.member), element("td", loan.dueDate));
    return row;
  }));
  $("log").replaceChildren(...state.log.map(entry => element("li", entry)));
}

$("scenario").addEventListener("change", showAnswer);
$("send").addEventListener("click", () => post("/api/ask", { scenario: $("scenario").value }));
$("switch").addEventListener("click", () => post("/api/agent", { enabled: !state.agentEnabled }));
refresh();
