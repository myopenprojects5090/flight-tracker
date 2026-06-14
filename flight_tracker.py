"""Simple flight tracker - store and query flights by number or date."""

import sqlite3
from datetime import date


class FlightTracker:
    def __init__(self, db_path="flights.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS flights (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                flight_number TEXT NOT NULL,
                departure_date TEXT NOT NULL,
                origin TEXT,
                destination TEXT,
                status TEXT DEFAULT 'scheduled',
                notes TEXT
            )
        """)
        self.conn.commit()

    def add_flight(self, flight_number, departure_date, origin=None, destination=None, status="scheduled", notes=None):
        """Add a flight to the tracker."""
        cursor = self.conn.execute(
            "INSERT INTO flights (flight_number, departure_date, origin, destination, status, notes) VALUES (?, ?, ?, ?, ?, ?)",
            (flight_number.upper(), str(departure_date), origin, destination, status, notes)
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_by_flight_number(self, flight_number):
        """Get all flights matching a flight number."""
        rows = self.conn.execute(
            "SELECT * FROM flights WHERE flight_number = ? ORDER BY departure_date",
            (flight_number.upper(),)
        ).fetchall()
        return [dict(r) for r in rows]

    def get_by_date(self, d):
        """Get all flights on a given date."""
        rows = self.conn.execute(
            "SELECT * FROM flights WHERE departure_date = ? ORDER BY flight_number",
            (str(d),)
        ).fetchall()
        return [dict(r) for r in rows]

    def get_all(self):
        """Get all flights ordered by date."""
        rows = self.conn.execute(
            "SELECT * FROM flights ORDER BY departure_date, flight_number"
        ).fetchall()
        return [dict(r) for r in rows]

    def update_status(self, flight_id, status):
        """Update the status of a flight by ID."""
        self.conn.execute(
            "UPDATE flights SET status = ? WHERE id = ?",
            (status, flight_id)
        )
        self.conn.commit()

    def delete_flight(self, flight_id):
        """Delete a flight by ID."""
        self.conn.execute("DELETE FROM flights WHERE id = ?", (flight_id,))
        self.conn.commit()

    def close(self):
        self.conn.close()


def run_tests():
    """Run basic verification tests."""
    import os
    test_db = ":memory:"
    ft = FlightTracker(db_path=test_db)

    # Test add and retrieve by number
    fid = ft.add_flight("NZ1", "2026-07-01", "AKL", "SYD")
    assert fid == 1, f"Expected id=1, got {fid}"

    results = ft.get_by_flight_number("nz1")  # case-insensitive
    assert len(results) == 1, f"Expected 1 flight, got {len(results)}"
    assert results[0]["origin"] == "AKL"
    assert results[0]["destination"] == "SYD"

    # Test add more flights and retrieve by date
    ft.add_flight("NZ2", "2026-07-01", "AKL", "LAX")
    ft.add_flight("QF1", "2026-07-02", "SYD", "LHR")

    results = ft.get_by_date("2026-07-01")
    assert len(results) == 2, f"Expected 2 flights on date, got {len(results)}"

    # Test get all
    all_flights = ft.get_all()
    assert len(all_flights) == 3

    # Test update status
    ft.update_status(1, "departed")
    flight = ft.get_by_flight_number("NZ1")[0]
    assert flight["status"] == "departed"

    # Test delete
    ft.delete_flight(2)
    all_flights = ft.get_all()
    assert len(all_flights) == 2

    ft.close()
    print("All tests passed!")


if __name__ == "__main__":
    run_tests()
