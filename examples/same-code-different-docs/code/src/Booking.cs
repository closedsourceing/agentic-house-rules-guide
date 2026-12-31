namespace KettleLane;

public enum BookingKind { Standard, Community }

public sealed record Booking(BookingKind Kind, DateTimeOffset Start, DateTimeOffset End);
