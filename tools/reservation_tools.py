
import os
import csv
import re
from datetime import datetime, date, time, timedelta
from uuid import uuid4

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
RESERVATIONS_FILE = os.path.join(DATA_DIR, "reservations.csv")


# Restaurant tables
TABLES = {
    1: {"seats": 2, "area": "Indoor"},
    2: {"seats": 2, "area": "Indoor"},
    3: {"seats": 2, "area": "Indoor"},
    4: {"seats": 4, "area": "Indoor"},
    5: {"seats": 4, "area": "Indoor"},
    6: {"seats": 4, "area": "Indoor"},
    7: {"seats": 4, "area": "Indoor"},
    8: {"seats": 6, "area": "Family Hall"},
    9: {"seats": 6, "area": "Family Hall"},
    10: {"seats": 10, "area": "Private Room"}
}


def is_valid_reservation_time(reservation_date, start_time):
    """Validate reservation date and time."""

    booking_date = datetime.strptime(
        reservation_date, "%Y-%m-%d"
    ).date()

    booking_time = datetime.strptime(
        start_time, "%H:%M"
    ).time()

    if booking_date < date.today():
        return False, "Past dates are not allowed."

    if booking_date > date.today() + timedelta(days=30):
        return False, "Reservations can only be made 30 days ahead."

    if booking_date.weekday() == 4:
        opening_time = time(14, 0)
    else:
        opening_time = time(12, 0)

    last_start_time = time(21, 30)

    if booking_time < opening_time or booking_time > last_start_time:
        return False, "Restaurant is closed or reservation time is unavailable."

    if booking_date == date.today() and booking_time <= datetime.now().time():
        return False, "Please select a future reservation time."

    return True, "Valid reservation time."


def find_available_table(reservation_date, start_time, party_size):
    """Find the smallest available table."""

    if party_size < 1 or party_size > 10:
        return None

    booking_start = datetime.strptime(
        f"{reservation_date} {start_time}",
        "%Y-%m-%d %H:%M"
    )

    booking_end = booking_start + timedelta(minutes=90)
    booked_tables = set()

    if os.path.exists(RESERVATIONS_FILE):
        with open(
            RESERVATIONS_FILE, "r",
            newline="", encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                if row["date"] != reservation_date:
                    continue

                if row["status"] != "Confirmed":
                    continue

                existing_start = datetime.strptime(
                    f"{row['date']} {row['start_time']}",
                    "%Y-%m-%d %H:%M"
                )

                existing_end = existing_start + timedelta(minutes=90)

                if booking_start < existing_end and booking_end > existing_start:
                    booked_tables.add(int(row["table_no"]))

    suitable_tables = sorted(
        TABLES.items(),
        key=lambda item: item[1]["seats"]
    )

    for table_no, details in suitable_tables:
        if details["seats"] >= party_size and table_no not in booked_tables:
            return table_no

    return None


def create_reservation(name, email, reservation_date, start_time, party_size):
    """Validate customer information and create reservation."""

    # Validate name
    if not isinstance(name, str) or not name.strip():
        return {
            "success": False,
            "message": "Please provide your full name."
        }

    name = name.strip()

    invalid_values = [
        "pending",
        "please provide",
        "not provided",
        "unknown",
        "n/a",
        "none"
    ]

    if any(value in name.lower() for value in invalid_values):
        return {
            "success": False,
            "message": "A valid customer name is required. Please ask the customer."
        }

    # Validate email
    if not isinstance(email, str) or not email.strip():
        return {
            "success": False,
            "message": "Please provide your email address."
        }

    email = email.strip()

    if any(value in email.lower() for value in invalid_values):
        return {
            "success": False,
            "message": "A valid email address is required."
        }

    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if not re.match(email_pattern, email):
        return {
            "success": False,
            "message": "Please provide a valid email address."
        }

    # Validate party size
    if not isinstance(party_size, int) or isinstance(party_size, bool):
        return {
            "success": False,
            "message": "Party size must be a whole number."
        }

    if party_size < 1:
        return {
            "success": False,
            "message": "Party size must be at least 1."
        }

    if party_size > 10:
        return {
            "success": False,
            "message": "For groups larger than 10, please contact the manager."
        }

    # Validate date and time
    try:
        valid, message = is_valid_reservation_time(
            reservation_date, start_time
        )
    except (ValueError, TypeError):
        return {
            "success": False,
            "message": "Invalid date or time. Use YYYY-MM-DD and HH:MM."
        }

    if not valid:
        return {
            "success": False,
            "message": message
        }

    # Find available table
    table_no = find_available_table(
        reservation_date, start_time, party_size
    )

    if table_no is None:
        return {
            "success": False,
            "message": "No suitable table is available at this time. Please try another time."
        }

    # Save reservation
    os.makedirs(DATA_DIR, exist_ok=True)

    file_exists = os.path.exists(RESERVATIONS_FILE)

    reservation_id = "RES-" + uuid4().hex[:8].upper()

    with open(
        RESERVATIONS_FILE, "a",
        newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "reservation_id",
                "name",
                "email",
                "date",
                "start_time",
                "party_size",
                "table_no",
                "status"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "reservation_id": reservation_id,
            "name": name,
            "email": email,
            "date": reservation_date,
            "start_time": start_time,
            "party_size": party_size,
            "table_no": table_no,
            "status": "Confirmed"
        })

    return {
        "success": True,
        "reservation_id": reservation_id,
        "name": name,
        "email": email,
        "date": reservation_date,
        "start_time": start_time,
        "party_size": party_size,
        "table_no": table_no,
        "message": "Reservation confirmed successfully."
    }
