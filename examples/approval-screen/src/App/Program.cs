using System.Text.Json.Serialization;
using ToolLibrary.Agentic;
using ToolLibrary.App;
using ToolLibrary.Business;

var builder = WebApplication.CreateBuilder(args);
builder.Services.ConfigureHttpJsonOptions(options =>
    options.SerializerOptions.Converters.Add(new JsonStringEnumConverter()));
builder.Services.AddSingleton(new LoanDesk(
[
    new(new(1), new("Sam"), "Drill", new(2027, 1, 15)),
    new(new(2), new("Sam"), "Ladder", new(2027, 1, 12), reservedByOther: true),
    new(new(3), new("Alex"), "Sewing machine", new(2027, 1, 20))
]));

var app = builder.Build();

app.Use((context, next) =>
{
    context.Response.Headers.ContentSecurityPolicy = "default-src 'self'";
    return next(context);
});
app.UseDefaultFiles();
app.UseStaticFiles();

// Demo only: there is no login. In a real system, this comes from the session.
var caller = new MemberId("Sam");

app.MapGet("/api/state", (LoanDesk desk) => new
{
    desk.AgentEnabled, desk.Pending, desk.Log, Scenarios = ScriptedAgent.Answers,
    Loans = desk.Loans.Select(loan => new { loan.Item, Member = loan.Member.Name, loan.DueDate })
});
app.MapPost("/api/ask", (Ask ask, LoanDesk desk) =>
    ScriptedAgent.Answers.TryGetValue(ask.Scenario, out var answer)
        ? Results.Text(desk.Handle(answer, caller))
        : Results.NotFound());
app.MapPost("/api/requests/{id:int}/confirm", (int id, Seen seen, LoanDesk desk) =>
    desk.Confirm(id, seen.LoanVersion, caller));
app.MapPost("/api/requests/{id:int}/approve", (int id, Seen seen, LoanDesk desk) =>
    desk.Approve(id, seen.LoanVersion));
app.MapPost("/api/requests/{id:int}/reject", (int id, LoanDesk desk) => desk.Reject(id));
app.MapPost("/api/agent", (AgentSwitch body, LoanDesk desk) => desk.SwitchAgent(body.Enabled));

app.Run();

internal sealed record Ask(string Scenario);
internal sealed record Seen(int LoanVersion);
internal sealed record AgentSwitch(bool Enabled);
