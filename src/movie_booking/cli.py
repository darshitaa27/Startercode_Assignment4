"""Run a small booking demonstration from the installed package."""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def main():
    movie = Movie("Evening Show", 20)
    result = BookingSystem().book_ticket(Customer("Guest", 25), movie, 2)
    print(result["message"])
    print(f"Tickets booked: {result['tickets']}")
    print(f"Seats remaining: {movie.available_seats}")


if __name__ == "__main__":
    main()
