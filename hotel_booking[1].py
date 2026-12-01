"""
Hotel Room Booking and Billing System
Python Mini Project - First Year Engineering
Name: Sejal Pandey | PRN: 26013010847
"""

GST_RATE = 0.12        # 12% GST on room tariff
DISCOUNT_RATE = 0.10   # 10% discount for stays of 5 nights or more

# Room database: room number -> details
rooms = {
    101: {"type": "Standard", "rate": 1500, "guest": None, "nights": 0},
    102: {"type": "Standard", "rate": 1500, "guest": None, "nights": 0},
    201: {"type": "Deluxe",   "rate": 2500, "guest": None, "nights": 0},
    202: {"type": "Deluxe",   "rate": 2500, "guest": None, "nights": 0},
    301: {"type": "Suite",    "rate": 4500, "guest": None, "nights": 0},
}


def get_number(prompt, is_valid=None):
    """Keep asking until the user enters a valid whole number."""
    while True:
        try:
            value = int(input(prompt))
            if is_valid is None or is_valid(value):
                return value
        except ValueError:
            pass
        print("Invalid input, please try again.")


def menu():
    print("\n====== HOTEL MENU ======")
    print("1. View Rooms")
    print("2. Book a Room")
    print("3. Checkout & Bill")
    print("4. View Bookings")
    print("5. Exit")


def show_rooms():
    print("\nRoom  Type      Rate/Night  Status")
    print("-" * 40)
    for no, r in rooms.items():
        status = "Booked" if r["guest"] else "Available"
        print(f"{no:<5} {r['type']:<9} Rs.{r['rate']:<8} {status}")


def book_room():
    no = get_number("Enter room number: ", lambda n: n in rooms)
    if rooms[no]["guest"]:
        print("Sorry, this room is already booked.")
        return
    name = input("Guest name: ").strip().title()
    nights = get_number("Number of nights: ", lambda n: n > 0)
    rooms[no]["guest"] = name
    rooms[no]["nights"] = nights
    print(f"Room {no} booked for {name} ({nights} night/s).")


def show_bookings():
    booked = {no: r for no, r in rooms.items() if r["guest"]}
    if not booked:
        print("\nNo active bookings.")
        return
    print("\nActive Bookings")
    print("-" * 40)
    for no, r in booked.items():
        print(f"Room {no} | {r['guest']} | {r['nights']} night/s")


def checkout():
    no = get_number("Enter room number for checkout: ", lambda n: n in rooms)
    r = rooms[no]
    if not r["guest"]:
        print("This room is not booked.")
        return
    amount = r["rate"] * r["nights"]
    discount = amount * DISCOUNT_RATE if r["nights"] >= 5 else 0
    taxable = amount - discount
    gst = taxable * GST_RATE
    total = taxable + gst

    print("\n" + "=" * 34)
    print("         HOTEL BILL")
    print("=" * 34)
    print(f"Guest      : {r['guest']}")
    print(f"Room       : {no} ({r['type']})")
    print(f"Nights     : {r['nights']} x Rs.{r['rate']}")
    print(f"Amount     : Rs.{amount:.2f}")
    print(f"Discount   : Rs.{discount:.2f}")
    print(f"GST (12%)  : Rs.{gst:.2f}")
    print("-" * 34)
    print(f"TOTAL      : Rs.{total:.2f}")
    print("=" * 34)
    print("Thank you for staying with us!")
    r["guest"], r["nights"] = None, 0      # room becomes available again


def main():
    print("Welcome to the Hotel Room Booking System")
    while True:
        menu()
        choice = get_number("Enter choice (1-5): ", lambda n: 1 <= n <= 5)
        if choice == 1:
            show_rooms()
        elif choice == 2:
            book_room()
        elif choice == 3:
            checkout()
        elif choice == 4:
            show_bookings()
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
