using KettleLane;
using Xunit;

public class BookingRulesTests
{
    private static readonly DateTimeOffset Start = new(2026, 5, 9, 10, 0, 0, TimeSpan.Zero);

    private static Booking TwoHours(BookingKind kind = BookingKind.Standard) =>
        new(kind, Start, Start.AddHours(2));

    [Fact]
    public void Standard_booking_costs_the_hourly_rate() =>
        Assert.Equal(48m, BookingRules.Price(TwoHours()));

    [Fact]
    public void Community_booking_costs_nothing() =>
        Assert.Equal(0m, BookingRules.Price(TwoHours(BookingKind.Community)));

    [Theory]
    [InlineData(48, 0)]
    [InlineData(47, 24)]
    public void Late_cancellation_costs_half(int hoursBefore, int fee) =>
        Assert.Equal(fee, BookingRules.CancellationFee(TwoHours(), Start.AddHours(-hoursBefore)));

    [Theory]
    [InlineData(44, false)]
    [InlineData(45, true)]
    public void Bookings_need_a_gap(int minutes, bool allowed)
    {
        var first = TwoHours();
        var next = first with { Start = first.End.AddMinutes(minutes), End = first.End.AddHours(3) };
        Assert.Equal(allowed, BookingRules.CanFollow(first, next));
    }
}
