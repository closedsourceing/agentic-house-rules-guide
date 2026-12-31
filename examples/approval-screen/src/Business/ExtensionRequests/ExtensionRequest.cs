namespace ToolLibrary.Business;

// The member confirms the meaning. Staff approve the exception.
public enum Step { MemberConfirms, StaffApprove, Closed }

public enum Outcome { Extended, WaitsForStaff, Refused, NotOpen, NotYourRequest, LoanHasChanged }

// The way from a wish to an extended loan. It does not know, and does not care, who proposed it.
public sealed class ExtensionRequest
{
    private readonly MemberId caller;

    private ExtensionRequest(int id, LoanId loan, MemberId caller, int days) =>
        (Id, Loan, this.caller, Days) = (id, loan, caller, days);

    public int Id { get; }
    public LoanId Loan { get; }
    public int Days { get; }
    public Step Step { get; private set; } = Step.MemberConfirms;

    // Returns nothing if the rules forbid the extension.
    public static ExtensionRequest? Open(int id, Loan loan, MemberId caller, int days) =>
        loan.MayExtend(caller, days) == Decision.Refuse ? null : new(id, loan.Id, caller, days);

    // seenVersion is the version of the loan that was on the person's screen.
    public (Outcome Outcome, Loan Loan) Confirm(Loan loan, int seenVersion, MemberId member)
    {
        if (Problem(Step.MemberConfirms, loan, seenVersion) is { } problem) return (problem, loan);
        if (member != caller) return (Outcome.NotYourRequest, loan);
        if (loan.MayExtend(caller, Days) != Decision.NeedsApproval) return Finish(loan);

        Step = Step.StaffApprove;
        return (Outcome.WaitsForStaff, loan);
    }

    public (Outcome Outcome, Loan Loan) Approve(Loan loan, int seenVersion) =>
        Problem(Step.StaffApprove, loan, seenVersion) is { } problem ? (problem, loan) : Finish(loan);

    private Outcome? Problem(Step expected, Loan loan, int seenVersion) =>
        Step != expected || loan.Id != Loan ? Outcome.NotOpen
        : loan.Version != seenVersion ? Outcome.LoanHasChanged
        : null;

    private (Outcome, Loan) Finish(Loan loan)
    {
        Step = Step.Closed;
        return loan.MayExtend(caller, Days) == Decision.Refuse
            ? (Outcome.Refused, loan)
            : (Outcome.Extended, loan.Extend(Days));
    }
}
