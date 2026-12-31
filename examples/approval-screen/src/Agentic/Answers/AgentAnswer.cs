using System.Text.Json;
using System.Text.Json.Serialization;

namespace ToolLibrary.Agentic;

// The catalogue: everything the agent may put on the screen.
// It names facts, but it never supplies their values.
public enum Fact { Item, Member, DueDate, RequestedDays, Reservation, EarlierExtension }

[JsonPolymorphic(TypeDiscriminatorPropertyName = "kind")]
[JsonDerivedType(typeof(FactBlock), "fact")]
[JsonDerivedType(typeof(NoteBlock), "note")]
public abstract record Block;
public sealed record FactBlock(Fact Fact) : Block;
public sealed record NoteBlock(string Text) : Block;

// The only thing the agent may produce: a proposal and a choice of blocks.
// LoanId is a plain number here, because nobody has checked it yet.
public sealed record AgentAnswer(int LoanId, int Days, IReadOnlyList<Block> Blocks)
{
    private const int MaxBlocks = 8;
    private const int MaxNoteLength = 300;

    // Strict: unknown or missing properties are errors, not details to ignore.
    private static readonly JsonSerializerOptions Options = new(JsonSerializerOptions.Strict)
    {
        PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
        AllowOutOfOrderMetadataProperties = true,
        Converters = { new JsonStringEnumConverter(JsonNamingPolicy.CamelCase, allowIntegerValues: false) }
    };

    public static AgentAnswer? TryParse(string json)
    {
        try
        {
            var answer = JsonSerializer.Deserialize<AgentAnswer>(json, Options);
            return answer is not null && answer.Blocks.Count <= MaxBlocks && answer.Blocks.All(IsValid)
                ? answer
                : null;
        }
        // .NET throws NotSupportedException, not JsonException, if a block does not say its kind.
        catch (Exception error) when (error is JsonException or NotSupportedException)
        {
            return null;
        }
    }

    private static bool IsValid(Block? block) => block switch
    {
        FactBlock fact => Enum.IsDefined(fact.Fact),
        NoteBlock note => note.Text.Length is > 0 and <= MaxNoteLength,
        _ => false
    };
}
