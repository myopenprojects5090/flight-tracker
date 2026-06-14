# Flight Tracker

A simple Python flight tracker that stores and queries flights by number or date using SQLite.

## Features

- Add flights with number, date, origin, destination, status, notes
- Query by flight number (case-insensitive)
- Query by departure date
- Update flight status
- Delete flights

## Usage

```python
from flight_tracker import FlightTracker

ft = FlightTracker()

# Add a flight
fid = ft.add_flight("NZ1", "2026-07-01", "AKL", "SYD")

# Query by number
flights = ft.get_by_flight_number("NZ1")

# Query by date
flights = ft.get_by_date("2026-07-01")

# Update status
ft.update_status(fid, "departed")

# Delete
ft.delete_flight(fid)

ft.close()
```

## Tests

Run the built-in tests:

```bash
python flight_tracker.py
```

All tests should pass ✅.
