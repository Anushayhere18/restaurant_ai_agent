
import json
import os
import csv
from datetime import datetime
from uuid import uuid4


# Project paths
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MENU_FILE = os.path.join(
    BASE_DIR, "knowledge_base", "restaurant.json"
)

DATA_DIR = os.path.join(BASE_DIR, "data")

ORDERS_FILE = os.path.join(DATA_DIR, "orders.csv")


# Load restaurant menu
with open(MENU_FILE, "r", encoding="utf-8") as file:
    restaurant_data = json.load(file)

MENU = restaurant_data["menu"]


# Delivery areas and charges
DELIVERY_AREAS = {
    "Clifton": {"fee": 100, "time": "30-40 minutes"},
    "DHA": {"fee": 150, "time": "35-50 minutes"},
    "Saddar": {"fee": 200, "time": "40-55 minutes"},
    "PECHS": {"fee": 250, "time": "45-60 minutes"}
}


# Calculate order total
def calculate_order(items, delivery_area):

    if not isinstance(items, list) or not items:
        return {
            "success": False,
            "message": "Please select at least one item."
        }

    order_items = []
    subtotal = 0

    for item in items:

        if not isinstance(item, dict):
            return {
                "success": False,
                "message": "Invalid order item."
            }

        item_id = str(item.get("item_id", "")).upper()
        quantity = item.get("quantity")

        if not isinstance(quantity, int) or isinstance(quantity, bool):
            return {
                "success": False,
                "message": "Quantity must be a whole number."
            }

        if quantity < 1 or quantity > 20:
            return {
                "success": False,
                "message": "Quantity must be between 1 and 20."
            }

        menu_item = next(
            (food for food in MENU if food["id"] == item_id),
            None
        )

        if menu_item is None:
            return {
                "success": False,
                "message": f"Invalid menu item: {item_id}"
            }

        item_total = menu_item["price"] * quantity
        subtotal += item_total

        order_items.append({
            "item_id": item_id,
            "name": menu_item["name"],
            "quantity": quantity,
            "unit_price": menu_item["price"],
            "total": item_total
        })

    # Validate delivery area
    area = delivery_area.strip()

    delivery = next(
        (
            details for name, details in DELIVERY_AREAS.items()
            if name.lower() == area.lower()
        ),
        None
    )

    if delivery is None:
        return {
            "success": False,
            "message": (
                "Delivery is available only in "
                "Clifton, DHA, Saddar and PECHS."
            )
        }

    # Minimum order validation
    if subtotal < 800:
        return {
            "success": False,
            "message": (
                f"Minimum order is Rs. 800. "
                f"Your subtotal is Rs. {subtotal}."
            )
        }

    delivery_fee = delivery["fee"]
    grand_total = subtotal + delivery_fee

    return {
        "success": True,
        "items": order_items,
        "subtotal": subtotal,
        "delivery_area": area,
        "delivery_fee": delivery_fee,
        "delivery_time": delivery["time"],
        "grand_total": grand_total
    }


# Save confirmed order
def save_order(name, email, address, order_details):

    # Validate customer information
    if not all(
        isinstance(value, str) and value.strip()
        for value in [name, email, address]
    ):
        return {
            "success": False,
            "message": "Name, email and address are required."
        }

    # Accept dictionary order details only
    if not isinstance(order_details, dict):
        return {
            "success": False,
            "message": "Invalid order details. Please calculate the order again."
        }

    if not order_details.get("success"):
        return {
            "success": False,
            "message": "Order calculation must be completed first."
        }

    if not order_details.get("items"):
        return {
            "success": False,
            "message": "Order must contain at least one item."
        }

    # Verify delivery area from calculated order
    delivery_area = order_details.get("delivery_area", "")

    if delivery_area not in DELIVERY_AREAS:
        return {
            "success": False,
            "message": "Invalid delivery area."
        }

    # Verify order total
    expected_total = (
        order_details["subtotal"]
        + order_details["delivery_fee"]
    )

    if order_details["subtotal"] < 800:
        return {
            "success": False,
            "message": "Minimum order amount is Rs. 800."
        }

    if order_details["grand_total"] != expected_total:
        return {
            "success": False,
            "message": "Order total verification failed."
        }

    # Create data folder
    os.makedirs(DATA_DIR, exist_ok=True)

    file_exists = os.path.exists(ORDERS_FILE)

    # Generate unique Order ID
    order_id = "ORD-" + uuid4().hex[:8].upper()

    # Save order in CSV
    with open(
        ORDERS_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "order_id",
                "name",
                "email",
                "address",
                "items",
                "quantity",
                "total",
                "status",
                "created_at"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "order_id": order_id,
            "name": name.strip(),
            "email": email.strip(),
            "address": address.strip(),
            "items": json.dumps(order_details["items"]),
            "quantity": sum(
                item["quantity"]
                for item in order_details["items"]
            ),
            "total": order_details["grand_total"],
            "status": "Confirmed",
            "created_at": datetime.now().isoformat()
        })

    return {
        "success": True,
        "order_id": order_id,
        "message": "Your order has been saved successfully."
    }


print("Order Management Tools Loaded Successfully!")
