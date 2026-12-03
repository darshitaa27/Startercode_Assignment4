# Movie Ticket Booking System

CSCN73010 Assignment 4: packaging and automated acceptance testing.

## Build and verify

```bash
python -m pip install build pytest
python -m build
python -m venv .venv-clean
.venv-clean/bin/python -m pip install --no-deps dist/*.whl
.venv-clean/bin/python -m movie_booking.cli
.venv-clean/bin/movie-booking
python -m pip install -e .
python -m pytest -v
```

On Windows use `.venv-clean\Scripts\python.exe` and `.venv-clean\Scripts\movie-booking.exe` in place of the Linux paths.

The acceptance layer uses `BookingDriver` to set up customers and movies, request bookings, and observe outcomes without direct knowledge of production objects. Eight scenarios are documented in `tests/acceptance/acceptance_scenarios.md`.
