using Reqnroll;
using ToolLibrary.App;
using ToolLibrary.Agentic;
using ToolLibrary.Business;
using Xunit;

namespace ToolLibrary.Tests.Steps;

// Shared by all steps of one scenario.
public sealed class Library
{
    public IReadOnlyList<Loan> Loans { get; set; } = [];
    public LoanDesk Desk { get; set; } = new([]);
    public string LastResult { get; set; } = "";

    public LoanDesk NewDesk() => new(Loans);
    public int IdOf(string item) => Loans.SingleOrDefault(loan => loan.Item == item)?.Id.Value ?? 99;
}

[Binding]
public sealed class LoanSteps(Library library)
{
    private LoanDesk Desk => library.Desk;

    [Given("these loans")]
    public void GivenTheseLoans(DataTable table)
    {
        library.Loans = [.. table.Rows.Select((row, index) =>
            new Loan(new(index + 1), new(row["Member"]), row["Item"], DateOnly.Parse(row["Due date"]),
                reservedByOther: row["Somebody is waiting"] == "yes"))];
        library.Desk = library.NewDesk();
    }

    // Explains the scenario. The system cannot know this, and that is the point.
    [Given("Sam asked for the {string}")]
    public void GivenSamAskedFor(string item) => Assert.Contains(library.Loans, loan => loan.Item == item);

    [Given("the agent is switched off")]
    public void GivenTheAgentIsSwitchedOff() => Desk.SwitchAgent(false);

    [When("the agent proposes {int} more days for the {string} to {word}")]
    public void WhenTheAgentProposes(int days, string item, string member) =>
        library.LastResult = Desk.Handle(
            $$"""{ "loanId": {{library.IdOf(item)}}, "days": {{days}}, "blocks": [] }""", new(member));

    [When("Sam confirms")]
    public void WhenSamConfirms() => Confirm("Sam");

    [When("Alex confirms")]
    public void WhenAlexConfirms() => Confirm("Alex");

    [When("Sam says no")]
    [When("staff say no")]
    public void WhenSomebodySaysNo() => Desk.Reject(1);

    [When("staff approve")]
    public void WhenStaffApprove() => Desk.Approve(1, VersionOnScreen());

    [Then("the {string} is due on {word}")]
    public void ThenTheLoanIsDueOn(string item, string date) =>
        Assert.Equal(DateOnly.Parse(date), Desk.Loans.Single(loan => loan.Item == item).DueDate);

    [Then("no loan has changed")]
    public void ThenNoLoanHasChanged() => Assert.Equal(library.Loans, Desk.Loans);

    [Then("the request is refused")]
    public void ThenTheRequestIsRefused()
    {
        Assert.StartsWith("Refused", library.LastResult);
        Assert.Empty(Desk.Pending);
    }

    [Then("staff see the warning {string}")]
    public void ThenStaffSeeTheWarning(string text)
    {
        var screen = Assert.Single(Desk.Pending);
        Assert.Equal(Step.StaffApprove, screen.Step);
        Assert.Contains(screen.Lines, line => line.Kind == LineKind.Warning && line.Text == text);
    }

    private void Confirm(string member) => Desk.Confirm(1, VersionOnScreen(), new(member));

    // Every scenario has at most one request, so its number is always 1.
    private int VersionOnScreen() => Desk.Pending.SingleOrDefault()?.LoanVersion ?? 1;
}
