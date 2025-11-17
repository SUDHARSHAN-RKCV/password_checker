class PasswordView:
    @staticmethod
    def prompt_password():
        return input("Enter a password to check its strength: ")

    @staticmethod
    def display_strength(score):
        levels = {1: "Very Weak", 2: "Weak", 3: "Medium", 4: "Strong", 5: "Very Strong"}
        print(f"Password strength: {levels.get(score, 'Unknown')}")

    @staticmethod
    def offer_generate():
        return input("Generate a strong password? (y/n): ").lower().startswith('y')

    @staticmethod
    def show_generated(pwd):
        print("Generated password:", pwd)
