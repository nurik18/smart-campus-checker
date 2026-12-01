import unittest
from copy import deepcopy
from datetime import datetime, timedelta
from booking import check_and_book_room


class TestSmartCampusBooking(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 1, 10, 0)
        self.future_start = self.now + timedelta(hours=1)
        self.blocked_rooms = ["404B"]
        self.bookings = [
            {
                "room_id": "101A",
                "start_time": self.now + timedelta(hours=2),
                "duration_minutes": 60,
            }
        ]

    def test_valid_booking_and_boundary_120(self):
        initial_len = len(self.bookings)
        ok, msg = check_and_book_room(
            "102B", self.future_start, 120, self.bookings, self.blocked_rooms, self.now
        )
        self.assertTrue(ok)
        self.assertIn("confirmed", msg)
        self.assertEqual(len(self.bookings), initial_len + 1)

    def test_zero_duration_rejected(self):
        snapshot = deepcopy(self.bookings)
        ok, msg = check_and_book_room(
            "101A", self.future_start, 0, self.bookings, self.blocked_rooms, self.now
        )
        self.assertFalse(ok)
        self.assertIn("greater than 0", msg)
        self.assertEqual(self.bookings, snapshot)

    def test_past_start_time_rejected(self):
        snapshot = deepcopy(self.bookings)
        past = self.now - timedelta(minutes=10)
        ok, msg = check_and_book_room(
            "101A", past, 30, self.bookings, self.blocked_rooms, self.now
        )
        self.assertFalse(ok)
        self.assertEqual(self.bookings, snapshot)

    def test_blocked_room_rejected(self):
        snapshot = deepcopy(self.bookings)
        ok, msg = check_and_book_room(
            "404B", self.future_start, 60, self.bookings, self.blocked_rooms, self.now
        )
        self.assertFalse(ok)
        self.assertIn("blocked", msg)
        self.assertEqual(self.bookings, snapshot)

    def test_overlapping_booking_rejected(self):
        snapshot = deepcopy(self.bookings)
        overlap_start = self.now + timedelta(hours=2, minutes=30)
        ok, msg = check_and_book_room(
            "101A", overlap_start, 30, self.bookings, self.blocked_rooms, self.now
        )
        self.assertFalse(ok)
        self.assertIn("already booked", msg)
        self.assertEqual(self.bookings, snapshot)

    def test_adjacent_interval_allowed(self):
        adjacent_start = self.now + timedelta(hours=3)
        ok, _ = check_and_book_room(
            "101A", adjacent_start, 60, self.bookings, self.blocked_rooms, self.now
        )
        self.assertTrue(ok)


    def test_duration_121_rejected_with_clear_message(self):
        snapshot = deepcopy(self.bookings)
        ok, msg = check_and_book_room(
            "102B", self.future_start, 121, self.bookings, self.blocked_rooms, self.now
        )
        self.assertFalse(ok)
        self.assertIn("cannot exceed 120 minutes", msg)
        self.assertIn("121", msg)
        self.assertEqual(self.bookings, snapshot)

    def test_duration_121_rejected_with_clear_message(self):
        snapshot = deepcopy(self.bookings)
        ok, msg = check_and_book_room(
            "102B", self.future_start, 121, self.bookings, self.blocked_rooms, self.now
        )
        self.assertFalse(ok)
        self.assertIn("cannot exceed 120 minutes", msg)
        self.assertIn("121", msg)
        self.assertEqual(self.bookings, snapshot)

if __name__ == "__main__":
    unittest.main()
