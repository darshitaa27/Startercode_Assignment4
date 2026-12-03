"""Executable Given/When/Then acceptance scenarios using only the driver."""
import unittest
from drivers.booking_driver import BookingDriver


class BookingAcceptanceTests(unittest.TestCase):
    def given(self, seats, age):
        driver = BookingDriver()
        driver.create_movie("Evening Show", seats)
        driver.create_customer("Guest", age)
        return driver

    def test_successful_booking_reduces_seats(self):
        driver = self.given(20, 25)  # Given
        driver.book_tickets(2)  # When
        self.assertTrue(driver.booking_succeeded())  # Then
        self.assertEqual(driver.remaining_seats(), 18)

    def test_minimum_age_books_last_seat(self):
        driver = self.given(1, 13)  # Given
        driver.book_tickets(1)  # When
        self.assertTrue(driver.booking_succeeded())  # Then
        self.assertEqual(driver.remaining_seats(), 0)

    def test_underage_customer(self):
        driver = self.given(10, 12)  # Given
        driver.book_tickets(1)  # When
        self.assertFalse(driver.booking_succeeded())  # Then
        self.assertEqual(driver.booking_message(), "Customer does not meet age requirement")
        self.assertEqual(driver.remaining_seats(), 10)

    def test_zero_quantity(self):
        driver = self.given(10, 25)  # Given
        driver.book_tickets(0)  # When
        self.assertFalse(driver.booking_succeeded())  # Then
        self.assertEqual(driver.booking_message(), "Invalid ticket quantity")
        self.assertEqual(driver.remaining_seats(), 10)

    def test_negative_quantity(self):
        driver = self.given(10, 25)  # Given
        driver.book_tickets(-1)  # When
        self.assertFalse(driver.booking_succeeded())  # Then
        self.assertEqual(driver.booking_message(), "Invalid ticket quantity")
        self.assertEqual(driver.remaining_seats(), 10)

    def test_insufficient_seats(self):
        driver = self.given(2, 25)  # Given
        driver.book_tickets(3)  # When
        self.assertFalse(driver.booking_succeeded())  # Then
        self.assertEqual(driver.booking_message(), "Not enough seats available")
        self.assertEqual(driver.remaining_seats(), 2)

    def test_sold_out_movie(self):
        driver = self.given(0, 25)  # Given
        driver.book_tickets(1)  # When
        self.assertFalse(driver.booking_succeeded())  # Then
        self.assertEqual(driver.booking_message(), "Movie sold out")
        self.assertEqual(driver.remaining_seats(), 0)

    def test_subsequent_booking_after_sellout(self):
        driver = self.given(2, 25)  # Given
        driver.book_tickets(2)
        self.assertTrue(driver.booking_succeeded())
        driver.book_tickets(1)  # When
        self.assertFalse(driver.booking_succeeded())  # Then
        self.assertEqual(driver.booking_message(), "Movie sold out")
        self.assertEqual(driver.remaining_seats(), 0)


if __name__ == "__main__":
    unittest.main()
