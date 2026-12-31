using ToolLibrary.Agentic;
using ToolLibrary.Business;

namespace ToolLibrary.App;

public enum LineKind { Warning, Fact, AgentNote }

public sealed record Line(LineKind Kind, string Label, string Text);

// Turns the agent's choice into a screen a person can trust.
public static class ScreenBuilder
{
    private static readonly Fact[] AlwaysShown = [Fact.Item, Fact.Member, Fact.DueDate, Fact.RequestedDays];

    public static IReadOnlyList<Line> Build(AgentAnswer answer, Loan loan)
    {
        var chosen = answer.Blocks.OfType<FactBlock>().Select(block => block.Fact);
        var notes = answer.Blocks.OfType<NoteBlock>();

        return
        [
            // Warnings come from the system. The agent cannot leave them out.
            .. Warnings(loan),
            // The agent chooses the order and extra facts. It cannot drop the important ones.
            .. chosen.Concat(AlwaysShown).Distinct().Select(fact => ToLine(fact, loan, answer.Days)),
            .. notes.Select(note => new Line(LineKind.AgentNote, "The agent says (not checked)", note.Text))
        ];
    }

    private static IEnumerable<Line> Warnings(Loan loan)
    {
        if (loan.ReservedByOther)
            yield return new(LineKind.Warning, "Warning", "Another member is waiting for this item.");
        if (loan.AlreadyExtended)
            yield return new(LineKind.Warning, "Warning", "This loan was already extended once.");
    }

    private static Line ToLine(Fact fact, Loan loan, int days)
    {
        var (label, text) = fact switch
        {
            Fact.Item => ("Item", loan.Item),
            Fact.Member => ("Member", loan.Member.Name),
            Fact.DueDate => ("Due date", $"{loan.DueDate:yyyy-MM-dd} → {loan.DueDate.AddDays(days):yyyy-MM-dd}"),
            Fact.RequestedDays => ("Extension", $"{days} days"),
            Fact.Reservation => ("Reservation", loan.ReservedByOther ? "Yes" : "No"),
            Fact.EarlierExtension => ("Extended before", loan.AlreadyExtended ? "Yes" : "No"),
            _ => throw new ArgumentOutOfRangeException(nameof(fact))
        };
        return new(LineKind.Fact, label, text);
    }
}
