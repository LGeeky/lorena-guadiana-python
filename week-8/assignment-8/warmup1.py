def safe_divide(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        return None


if __name__ == "__main__":
    numerator = float(input("Enter the numerator: "))
    denominator = float(input("Enter the denominator: "))

    result = safe_divide(numerator, denominator)

    if result is None:
        print("Can't divide by zero - please try a non-zero denominator.")
    else:
        print(f"{numerator} ÷ {denominator} = {result}")