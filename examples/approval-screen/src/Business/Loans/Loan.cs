namespace ToolLibrary.Business;

public readonly record struct LoanId(int Value);
public readonly record struct MemberId(string Name);

public enum Decision { Allow, NeedsApproval, Refuse }

// Protects its own rules. Everybody may read a loan, but only an ExtensionRequest can extend it.
public sealed record Loan
{
    private const int LongestExtension = 7;

    public Loan(LoanId id, MemberId member, string item, DateOnly dueDate, bool reservedByOther = false) =>
        (Id, Member, Item, DueDate, ReservedByOther) = (id, member, item, dueDate, reservedByOther);

    public LoanId Id { get; }
    public MemberId Member { get; }
    public string Item { get; }
    public DateOnly DueDate { get; private init; }
    public bool ReservedByOther { get; }
    public bool AlreadyExtended { get; private init; }

    // Changes with every extension, so an approval can refer to what the person saw.
    public int Version { get; private init; } = 1;

    public Decision MayExtend(MemberId caller, int days)
    {
        if (Member != caller) return Decision.Refuse;
        if (days is < 1 or > LongestExtension) return Decision.Refuse;
        if (AlreadyExtended || ReservedByOther) return Decision.NeedsApproval;
        return Decision.Allow;
    }

    internal Loan Extend(int days) => this with
    {
        DueDate = DueDate.AddDays(days),
        AlreadyExtended = true,
        Version = Version + 1
    };
}
