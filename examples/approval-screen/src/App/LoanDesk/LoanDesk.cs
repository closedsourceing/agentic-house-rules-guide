using ToolLibrary.Agentic;
using ToolLibrary.Business;

namespace ToolLibrary.App;

public sealed record PendingScreen(int Id, Step Step, int LoanVersion, IReadOnlyList<Line> Lines);

// Connects the agentic part, the business part, people and the log. It has no rules of its own.
// It holds the loans, so it is the one part that we must trust and review closely.
// All data is in memory, because this is a demo.
public sealed class LoanDesk(IEnumerable<Loan> loans)
{
    private readonly Lock gate = new();
    private readonly Dictionary<LoanId, Loan> loans = loans.ToDictionary(loan => loan.Id);
    private readonly Dictionary<int, (ExtensionRequest Request, AgentAnswer Answer)> pending = [];
    private readonly List<string> log = [];
    private bool agentEnabled = true;
    private int lastRequestId;

    public bool AgentEnabled { get { lock (gate) return agentEnabled; } }
    public IReadOnlyList<Loan> Loans { get { lock (gate) return [.. loans.Values]; } }
    public IReadOnlyList<string> Log { get { lock (gate) return [.. log]; } }

    public IReadOnlyList<PendingScreen> Pending
    {
        get
        {
            lock (gate)
                return [.. pending.Values.Select(item =>
                {
                    var loan = loans[item.Request.Loan];
                    return new PendingScreen(item.Request.Id, item.Request.Step, loan.Version, ScreenBuilder.Build(item.Answer, loan));
                })];
        }
    }

    public void SwitchAgent(bool enabled)
    {
        lock (gate)
        {
            agentEnabled = enabled;
            Write(enabled ? "Agent switched on." : "Agent switched off.");
        }
    }

    // The border: an unchecked answer comes in, and only the business part can make a request of it.
    // caller comes from the signed-in session, never from the agent.
    public string Handle(string agentJson, MemberId caller)
    {
        lock (gate)
        {
            if (!agentEnabled) return Write("Refused: the agent is switched off.");
            if (AgentAnswer.TryParse(agentJson) is not { } answer)
                return Write("Refused: the agent's answer does not match the catalogue.");
            if (!loans.TryGetValue(new LoanId(answer.LoanId), out var loan))
                return Write("Refused: unknown loan.");
            if (ExtensionRequest.Open(lastRequestId + 1, loan, caller, answer.Days) is not { } request)
                return Write("Refused by the rules of the library.");

            lastRequestId = request.Id;
            pending.Add(request.Id, (request, answer));
            return Write($"Request {request.Id}: the member must confirm it.");
        }
    }

    public string Confirm(int requestId, int seenVersion, MemberId member) =>
        Continue(requestId, (request, loan) => request.Confirm(loan, seenVersion, member));

    public string Approve(int requestId, int seenVersion) =>
        Continue(requestId, (request, loan) => request.Approve(loan, seenVersion));

    public string Reject(int requestId)
    {
        lock (gate)
            return Write(pending.Remove(requestId)
                ? $"Request {requestId}: rejected."
                : Text(requestId, Outcome.NotOpen, null));
    }

    private string Continue(int requestId, Func<ExtensionRequest, Loan, (Outcome, Loan)> step)
    {
        lock (gate)
        {
            if (!pending.TryGetValue(requestId, out var item))
                return Write(Text(requestId, Outcome.NotOpen, null));

            var (outcome, loan) = step(item.Request, loans[item.Request.Loan]);
            loans[loan.Id] = loan;
            if (item.Request.Step == Step.Closed) pending.Remove(requestId);
            return Write(Text(requestId, outcome, loan));
        }
    }

    private static string Text(int requestId, Outcome outcome, Loan? loan) => $"Request {requestId}: " + outcome switch
    {
        Outcome.Extended => $"{loan!.Item} extended to {loan.DueDate:yyyy-MM-dd}.",
        Outcome.WaitsForStaff => "confirmed by the member, waits for staff.",
        Outcome.Refused => "refused by the rules of the library.",
        Outcome.NotOpen => "this step is not open.",
        Outcome.NotYourRequest => "only its member can confirm it.",
        Outcome.LoanHasChanged => "the loan has changed. Please look again.",
        _ => throw new ArgumentOutOfRangeException(nameof(outcome))
    };

    private string Write(string message)
    {
        log.Add(message);
        return message;
    }
}
