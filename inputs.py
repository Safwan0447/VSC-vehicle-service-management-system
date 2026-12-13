from checker import Checker


class Inputs:
    """Reads and checks everything the user types."""

    def __init__(self):
        # One Checker used by all the methods
        self.checker = Checker()

    def ask_plate(self):
        while True:
            text = input("Plate (example B-XY 1234): ").strip()
            if self.checker.check_plate(text):
                return text
            print(">> Not valid, try again.")

    def ask_model(self):
        while True:
            text = input("Car model: ").strip()
            if self.checker.check_model(text):
                return text
            print(">> Not valid, try again.")

    def ask_year(self):
        # Year has no check, it is plain text
        return input("Year: ").strip()

    def ask_name(self):
        while True:
            text = input("Owner name: ").strip()
            if self.checker.check_name(text):
                return text
            print(">> Not valid, try again.")

    def ask_phone(self):
        while True:
            text = input("Phone (Enter to skip): ").strip()
            if self.checker.check_phone(text):
                return text
            print(">> Not valid, try again.")

    def ask_hour(self):
        while True:
            text = input("Drop-off hour (7, 8, 9): ").strip()
            if self.checker.check_hour(text):
                return text
            print(">> Not valid, try again.")

    def ask_choice(self, prompt, allowed):
        # allowed is a range like "0-5"
        while True:
            text = input(prompt).strip()
            if self.checker.check_choice(text, allowed):
                return text
            print(">> Not valid, try again.")


if __name__ == "__main__":
    # Small self-test (type the answers)
    inputs = Inputs()
    print(inputs.ask_plate())
    print(inputs.ask_choice("Choose (0-5): ", "0-5"))
    print(inputs.ask_year())