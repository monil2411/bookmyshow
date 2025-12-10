class TicketBooking:
    def __init__(self):
        # Available options for movie and comedy shows
        self.movies = {
            "1": "Chhaava", "2": "Deva", "3": "SkyForce",
            "4": "Mufasa", "5": "Faati Ne?", "6": "Captain America: Brave New World", "7": "Mere Husband Ki Biwi"
        }
        self.comedians = {
            "1": "Samay Raina", "2": "Abhishek Upmanyu", "3": "Harsh Gujral",
            "4": "Zakir Khan", "5": "Aakash Gupta", "6": "Max Amini"
        }
        self.timings = [
            "10:00 AM", "12:30 PM", "3:00 PM", "5:30 PM", "8:00 PM", "10:30 PM"
        ]
        self.categories = {
            "1": ("Silver", 150), "2": ("Gold", 250),
            "3": ("Platinum", 300), "4": ("Recliner", 400)
        }
        self.snacks = {
            "1": ("Popcorn", 90), "2": ("Nachos", 140), "3": ("Coke", 80), "4": ("No snacks", 0)
        }

    def choose_show_type(self):
        """Ask the user if they want a movie or a comedy show."""
        choice = input("Do you want to book a Movie or a Stand-up Comedy Show? (Enter Movie/Comedy): ").strip().lower()
        return choice

    def display_options(self, options):
        """Display available movies or comedians."""
        for key, value in options.items():
            print(f"{key}. {value}")

    def select_option(self, options, prompt):
        """Allow the user to select a movie or a comedian."""
        choice = input(prompt)
        return options.get(choice, None)

    def select_timing(self):
        """Allow the user to select a show timing."""
        print("Available Timings:")
        for i, time in enumerate(self.timings, 1):
            print(f"{i}. {time}")
        choice = int(input("Select timing (Enter number): "))
        return self.timings[choice - 1] if 1 <= choice <= len(self.timings) else None

    def select_seat_category(self):
        """Allow the user to choose a seat category."""
        print("Seat Categories:")
        for key, value in self.categories.items():
            print(f"{key}. {value[0]} - ₹{value[1]} per seat")
        choice = input("Choose your seat category (Enter number): ")
        return self.categories.get(choice, None)

    def select_seats(self):
        """Allow the user to select the number of seats."""
        num_seats = int(input("Enter the number of seats: "))
        seat_numbers = [input("Enter seat number (A1, B2, etc.): ") for _ in range(num_seats)]
        return seat_numbers, num_seats

    def ask_for_snacks(self):
        """Allow the user to order snacks."""
        total_snack_cost = 0
        snack_list = []
        while True:
            print("Available Snacks:")
            for key, value in self.snacks.items():
                print(f"{key}. {value[0]} - ₹{value[1]}")
            choice = input("Select your snack option (Enter number, or 4 for no snacks): ")
            if choice == "4":
                break
            selected_snack = self.snacks.get(choice, None)
            if selected_snack:
                quantity = int(input(f"How many {selected_snack[0]}?: "))
                total_snack_cost += selected_snack[1] * quantity
                snack_list.append(f"{quantity}x {selected_snack[0]}")
        return total_snack_cost, snack_list

    def process_payment(self, total_cost):
        """Process the payment for the booking."""
        print(f"Total amount to pay: ₹{total_cost}")
        upi_id = input("Enter your UPI ID for payment: ")
        print("Payment successful!")
        return True

    def book_ticket(self):
        """Main function to handle ticket booking."""
        show_type = self.choose_show_type()
        if show_type == "movie":
            print("Available Movies:")
            self.display_options(self.movies)
            show = self.select_option(self.movies, "Enter the number of the movie you want to watch: ")
        elif show_type == "comedy":
            print("Available Stand-up Comedy Shows Aritist:")
            self.display_options(self.comedians)
            show = self.select_option(self.comedians, "Enter the number of the comedian you want to watch: ")
        else:
            print("Invalid choice! Please enter 'Movie' or 'Comedy'.")
            return

        if not show:
            print("Invalid selection!")
            return

        timing = self.select_timing()
        if not timing:
            print("Invalid timing selection!")
            return

        category = self.select_seat_category()
        if not category:
            print("Invalid seat category selection!")
            return

        seats, num_seats = self.select_seats()
        ticket_cost = num_seats * category[1]
        print(f"Booking confirmed for {show} at {timing}.")
        print(f"Seat Category: {category[0]}, Seats: {', '.join(seats)}")
        print(f"Total Ticket Cost: ₹{ticket_cost}")

        snack_cost, snack_list = self.ask_for_snacks()
        total_cost = ticket_cost + snack_cost
        print(f"Snacks Ordered: {', '.join(snack_list) if snack_list else 'None'}")
        print(f"Total Cost (Tickets + Snacks): ₹{total_cost}")

        self.process_payment(total_cost)
        print("Enjoy your show!")

if __name__ == "__main__":
    booking_system = TicketBooking()
    booking_system.book_ticket()
