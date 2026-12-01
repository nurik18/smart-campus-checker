from datetime import datetime, timedelta
from typing import Dict, List, Tuple


def check_and_book_room(
    room_id: str,
    start_time: datetime,
    duration_minutes: int,
    existing_bookings: List[Dict],
    blocked_rooms: List[str],
    now: datetime = None,
) -> Tuple[bool, str]:
    current_time = now or datetime.now()

    if start_time <= current_time:
        return False, "Invalid start time: booking must start in the future."

    if duration_minutes <= 0:
        return False, "Invalid duration: duration must be greater than 0 minutes."
    if duration_minutes > 120:
        return False, f"Invalid duration: booking cannot exceed 120 minutes (requested: {duration_minutes} min)."

    if room_id in blocked_rooms:
        return False, f"Room {room_id} is currently blocked and unavailable."

    end_time = start_time + timedelta(minutes=duration_minutes)

    for booking in existing_bookings:
        if booking["room_id"] == room_id:
            b_start = booking["start_time"]
            b_end = b_start + timedelta(minutes=booking["duration_minutes"])
            if start_time < b_end and end_time > b_start:
                return False, f"Room {room_id} is already booked during this time slot."

    existing_bookings.append(
        {
            "room_id": room_id,
            "start_time": start_time,
            "duration_minutes": duration_minutes,
        }
    )
    return True, f"Booking confirmed for room {room_id} ({duration_minutes} min)."
