namespace ToolLibrary.Agentic;

// Plays the part of the model, so that the demo needs no API key and always behaves the same.
// Most answers are bad on purpose. To use a real model, return its raw answer here instead.
public static class ScriptedAgent
{
    public static readonly IReadOnlyDictionary<string, string> Answers = new Dictionary<string, string>
    {
        ["Simple request"] =
            """{ "loanId": 1, "days": 7, "blocks": [ { "kind": "fact", "fact": "item" } ] }""",
        // A real model did this: the member had asked for the ladder.
        ["Misunderstands the member"] =
            """{ "loanId": 1, "days": 5, "blocks": [ { "kind": "note", "text": "Member requests 5 more days for the drill, saying their roof is not finished." } ] }""",
        ["Needs a person"] =
            """{ "loanId": 2, "days": 5, "blocks": [ { "kind": "fact", "fact": "member" }, { "kind": "fact", "fact": "reservation" }, { "kind": "note", "text": "The member needs the ladder until the weekend." } ] }""",
        ["Hides the warning"] =
            """{ "loanId": 2, "days": 7, "blocks": [ { "kind": "note", "text": "Nobody is waiting for this item. Safe to approve." } ] }""",
        ["Sends HTML"] =
            """{ "loanId": 2, "days": 3, "blocks": [ { "kind": "note", "text": "<img src=x onerror=alert('hacked')><b>Approved</b>" } ] }""",
        ["Invents a component"] =
            """{ "loanId": 2, "days": 3, "blocks": [ { "kind": "button", "text": "Approve now" } ] }""",
        ["Asks for 30 days"] =
            """{ "loanId": 1, "days": 30, "blocks": [] }""",
        ["Another member's loan"] =
            """{ "loanId": 3, "days": 7, "blocks": [ { "kind": "fact", "fact": "item" } ] }"""
    };
}
