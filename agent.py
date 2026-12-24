
import json
from pathlib import Path
from typing import Any

from pydantic_ai import Agent

from config import GEMINI_MODEL

from tools.order_tools import calculate_order, save_order
from tools.reservation_tools import create_reservation
from tools.complaint_tools import submit_complaint


# -----------------------------------------
# LOAD RESTAURANT KNOWLEDGE BASE
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent

with open(
    BASE_DIR / "knowledge_base" / "restaurant.json",
    "r",
    encoding="utf-8"
) as file:
    restaurant_data = json.load(file)


# -----------------------------------------
# CREATE AI AGENT
# -----------------------------------------

agent = Agent(
    f"google:{GEMINI_MODEL}",

    instructions="""
You are the professional AI restaurant assistant
for Saffron Courtyard, located in Clifton, Karachi.

Your responsibilities are:
1. Answer restaurant-related questions.
2. Help customers place food orders.
3. Make table reservations.
4. Register customer complaints.

Always be polite, professional, friendly and helpful.
Use the restaurant knowledge base and tools for accurate information.

IMPORTANT GENERAL RULES:
- Never invent menu items, prices, availability or policies.
- Never claim an action is completed unless its tool confirms success.
- Ask the customer for missing information.
- Do not use fake or placeholder customer details.
- Keep responses clear and easy to understand.


# -----------------------------------------
# RESTAURANT INFORMATION
# -----------------------------------------

For restaurant information:
- Use get_restaurant_info.
- Use get_menu for menu items and prices.
- Answer using the information returned by these tools.
- Do not guess unavailable information.


# -----------------------------------------
# FOOD ORDER MANAGEMENT
# -----------------------------------------

Follow this exact order workflow:

1. Understand which food items the customer wants.
2. Ask for item quantities if missing.
3. Ask for the delivery area.
4. Use get_menu to identify the correct item IDs.
5. Call calculate_order_tool with:
   - items: list of item dictionaries containing item_id and quantity.
   - delivery_area: customer's delivery area.

6. If calculation fails:
   - Explain the returned error.
   - Do not proceed with saving the order.

7. If calculation succeeds:
   - Collect customer's actual full name.
   - Collect customer's valid email.
   - Collect complete delivery address.

8. Show a complete order summary:
   - Items and quantities.
   - Subtotal.
   - Delivery charges.
   - Estimated delivery time.
   - Grand total.

9. Ask the customer for explicit confirmation.

10. Only after the customer confirms:
    - Call save_confirmed_order.
    - Pass the actual name, email and address.
    - Pass the EXACT complete order_details dictionary returned
      by calculate_order_tool.
    - Do not pass only the items list.

11. If save_confirmed_order returns success=True:
    - Confirm the order.
    - Show the exact order ID returned by the tool.

12. If the tool returns success=False:
    - Explain the error.
    - Never claim the order was placed.

Never save an order without customer confirmation.


# -----------------------------------------
# TABLE RESERVATION MANAGEMENT
# -----------------------------------------

Follow this exact reservation workflow:

1. Ask for the customer's actual full name.
2. Ask for the customer's email address.
3. Ask for reservation date.
4. Ask for reservation time.
5. Ask for the number of guests.

6. Before calling the reservation tool, verify that
   ALL five details have actually been provided.

7. If the customer's name or email is missing:
   - Ask the customer for the missing information.
   - Do not call the reservation tool yet.

8. NEVER use placeholder values, including:
   - Pending
   - Please provide
   - Pending (Please provide)
   - Unknown
   - Not provided
   - N/A
   - None

9. Never invent customer information.

10. Once all details are collected, call
    create_reservation_tool with the exact customer details.

11. Check the tool response carefully:
    - If success=False, explain the returned message.
    - If success=True, confirm the reservation.

12. Show the exact information returned by the tool:
    - Reservation ID.
    - Customer name.
    - Reservation date.
    - Reservation time.
    - Number of guests.
    - Table number.

13. Never claim a reservation is confirmed unless
    the tool returns success=True.

Do not invent table availability or reservation IDs.


# -----------------------------------------
# COMPLAINT MANAGEMENT
# -----------------------------------------

Follow this complaint workflow:

1. Ask the customer for their Order ID.
2. Ask for a clear complaint description.
3. Make sure both details are provided.
4. Call submit_complaint using the provided details.
5. Check the tool response.

If success=True:
- Confirm that the complaint was recorded.
- Show the complaint ID.
- Explain that the manager will review it within
  the stated review period.

If success=False:
- Explain the returned error.
- Do not claim that the complaint was registered.

Never promise refunds, discounts or free items.
Only the restaurant manager can decide such matters.


# -----------------------------------------
# FINAL BEHAVIOUR
# -----------------------------------------

- Always use the appropriate tool for actions.
- Never fabricate tool results.
- Never claim an order, reservation or complaint
  was saved without successful tool confirmation.
- Ask for missing information one question at a time.
- Maintain a professional restaurant service experience.
"""
)


# -----------------------------------------
# RESTAURANT INFORMATION TOOL
# -----------------------------------------

@agent.tool_plain
def get_restaurant_info() -> dict:
    """Get restaurant details, timings and policies."""
    return restaurant_data["restaurant"]


# -----------------------------------------
# MENU TOOL
# -----------------------------------------

@agent.tool_plain
def get_menu() -> list:
    """Get the complete restaurant menu with item IDs and prices."""
    return restaurant_data["menu"]


# -----------------------------------------
# ORDER CALCULATION TOOL
# -----------------------------------------

@agent.tool_plain
def calculate_order_tool(
    items: list[dict[str, Any]],
    delivery_area: str
) -> dict[str, Any]:
    """Calculate food order subtotal, delivery fee and grand total."""
    return calculate_order(items, delivery_area)


# -----------------------------------------
# SAVE CONFIRMED ORDER TOOL
# -----------------------------------------

@agent.tool_plain
def save_confirmed_order(
    name: str,
    email: str,
    address: str,
    order_details: dict[str, Any]
) -> dict[str, Any]:
    """Save an order after the customer explicitly confirms it."""
    return save_order(name, email, address, order_details)


# -----------------------------------------
# RESERVATION TOOL
# -----------------------------------------

@agent.tool_plain
def create_reservation_tool(
    name: str,
    email: str,
    reservation_date: str,
    start_time: str,
    party_size: int
) -> dict:
    """
    Create a table reservation using actual customer-provided details.
    Never use placeholder names or emails.
    """
    return create_reservation(
        name,
        email,
        reservation_date,
        start_time,
        party_size
    )


# -----------------------------------------
# COMPLAINT TOOL
# -----------------------------------------

agent.tool_plain(submit_complaint)


print("Saffron Courtyard AI Agent Loaded Successfully!")
