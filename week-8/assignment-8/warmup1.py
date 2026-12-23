def safe_divide(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        return None


if __name__ == "__main__":
    while True:
        user_input = input("Enter a number: ")

        try:
            number = float(user_input)
        except ValueError:
            print("That's not a valid number. Try again.")
        else:
            print(f"You entered: {number}")
            break