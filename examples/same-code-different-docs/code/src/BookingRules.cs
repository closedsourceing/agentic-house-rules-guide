namespace KettleLane;

public static class BookingRules
{
    private const decimal HourlyRate = 24m;
    private static readonly TimeSpan FreeCancellation = TimeSpan.FromHours(48);
    private static readonly TimeSpan Gap = TimeSpan.FromMinutes(45);

    public static decimal Price(Booking booking)
    {
        if (booking.Kind == BookingKind.Community) return 0m;
        return HourlyRate * (decimal)(booking.End - booking.Start).TotalHours;
    }

    public static decimal CancellationFee(Booking booking, DateTimeOffset cancelledAt)
    {
        if (booking.Start - cancelledAt >= FreeCancellation) return 0m;
        return Price(booking) / 2;
    }

    public static bool CanFollow(Booking earlier, Booking next) =>
        next.Start - earlier.End >= Gap;
}
