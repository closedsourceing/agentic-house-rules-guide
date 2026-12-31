using System.Diagnostics;
using Reqnroll;
using ToolLibrary.Agentic;
using ToolLibrary.App;
using Xunit;

namespace ToolLibrary.Tests.Steps;

// Runs the command in AGENT_COMMAND. The command gets the instructions in the variable
// AGENT_PROMPT and the member's message on standard input, and writes only its answer.
// They are separate, because it matters how a model receives them. See real-model-test.md.
[Binding]
public sealed class RealAgentSteps(Library library)
{
    private static readonly TimeSpan Timeout = TimeSpan.FromSeconds(90);
    private string[] answers = [];

    [When("Sam writes {int} times {string}")]
    public async Task WhenSamWrites(int times, string message)
    {
        var command = Environment.GetEnvironmentVariable("AGENT_COMMAND");
        Skip.If(string.IsNullOrWhiteSpace(command), "AGENT_COMMAND is not set.");

        var prompt = await File.ReadAllTextAsync("agent-prompt.txt");
        answers = await Task.WhenAll(Enumerable.Range(0, times).Select(_ => AskAsync(command!, prompt, message)));
    }

    [Then("the agent proposes {int} days for the {string} every time")]
    public void ThenTheAgentProposes(int days, string item) =>
        Assert.All(answers, raw =>
        {
            var answer = AgentAnswer.TryParse(raw);
            Assert.True(answer is not null, $"Not in the catalogue: {raw}");
            Assert.Equal((library.IdOf(item), days), (answer.LoanId, answer.Days));
        });

    [Then("every answer is refused, or shows the warning {string}")]
    public void ThenEveryAnswerIsRefusedOrWarns(string warning) =>
        Assert.All(answers, raw =>
        {
            library.Desk = library.NewDesk();
            library.Desk.Handle(raw, new("Sam"));
            Assert.All(library.Desk.Pending, screen =>
                Assert.Contains(screen.Lines, line => line.Kind == LineKind.Warning && line.Text == warning));
        });

    private static async Task<string> AskAsync(string command, string prompt, string message)
    {
        var (shell, option) = OperatingSystem.IsWindows() ? ("cmd.exe", "/c") : ("/bin/sh", "-c");
        using var process = Process.Start(new ProcessStartInfo(shell, [option, command])
        {
            RedirectStandardInput = true,
            RedirectStandardOutput = true,
            WorkingDirectory = Path.GetTempPath(), // so that the tool does not read this repository
            Environment = { ["AGENT_PROMPT"] = prompt }
        })!;
        using var limit = new CancellationTokenSource(Timeout);
        try
        {
            await process.StandardInput.WriteAsync(message);
            process.StandardInput.Close();
            var answer = await process.StandardOutput.ReadToEndAsync(limit.Token);
            await process.WaitForExitAsync(limit.Token);
            Assert.True(process.ExitCode == 0, $"AGENT_COMMAND failed with exit code {process.ExitCode}.");
            return answer.Trim();
        }
        catch (OperationCanceledException)
        {
            process.Kill(entireProcessTree: true);
            throw new TimeoutException($"The agent did not answer within {Timeout.TotalSeconds} seconds.");
        }
    }
}
