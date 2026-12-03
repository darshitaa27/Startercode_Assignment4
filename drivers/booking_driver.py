from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem

class BookingDriver:
    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._result = None

    def create_movie(self, title, seats):
        self._movie = Movie(title, seats)

    def create_customer(self, name, age):
        self._customer = Customer(name, age)

    def book_tickets(self, count):
        self._result = self._system.book_ticket(self._customer, self._movie, count)

    def booking_succeeded(self):
        return self._result["success"]

    def booking_message(self):
        return self._result["message"]

    def remaining_seats(self):
        return self._movie.available_seats
