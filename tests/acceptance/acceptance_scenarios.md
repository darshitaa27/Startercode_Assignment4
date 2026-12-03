# Feature: Movie Ticket Booking

Each scenario starts with a new driver. Given/When/Then cases:

| Scenario | Given seats / age | When tickets requested | Then outcome and remaining seats |
|---|---|---|---|
| Valid booking | 20 / 25 | 2 | Success; 18 remain |
| Minimum age, last seat | 1 / 13 | 1 | Success; 0 remain |
| Underage customer | 10 / 12 | 1 | Age rejection; 10 remain |
| Zero quantity | 10 / 25 | 0 | Quantity rejection; 10 remain |
| Negative quantity | 10 / 25 | -1 | Quantity rejection; 10 remain |
| Insufficient seats | 2 / 25 | 3 | Capacity rejection; 2 remain |
| Sold out | 0 / 25 | 1 | Sold-out rejection; 0 remain |
| Subsequent booking | 2 / 25, both already booked | 1 more | Sold-out rejection; 0 remain |

The matching executable Given/When/Then scenarios are in `test_acceptance.py`.
