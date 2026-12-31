using System.Reflection;
using ToolLibrary.Agentic;
using ToolLibrary.Business;
using Xunit;

// The border between the agentic part and the business part.
public class BorderTests
{
    private static readonly Assembly Business = typeof(Loan).Assembly;
    private static readonly Assembly Agentic = typeof(AgentAnswer).Assembly;

    [Fact]
    public void The_business_part_knows_nothing_about_agents_the_web_or_json() =>
        Assert.DoesNotContain(Business.GetReferencedAssemblies(), name =>
            name.Name!.StartsWith("ToolLibrary.") || name.Name.StartsWith("Microsoft.AspNetCore") || name.Name == "System.Text.Json");

    [Fact]
    public void The_agentic_part_does_not_know_the_loans_or_the_application() =>
        Assert.DoesNotContain(Agentic.GetReferencedAssemblies(), name => name.Name!.StartsWith("ToolLibrary."));

    [Fact]
    public void A_loan_offers_no_way_to_change_it_from_outside()
    {
        Assert.DoesNotContain(typeof(Loan).GetProperties(), property => property.SetMethod is { IsPublic: true });
        Assert.Null(typeof(Loan).GetMethod("Extend", BindingFlags.Public | BindingFlags.Instance));
    }
}
