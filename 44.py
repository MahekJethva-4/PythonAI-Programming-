try:
    num = int(input("Enter a positive number: "))

    assert num > 0, "Number must be positive."

    print("The number is:", num)

except AssertionError as e:
    print("Assertion Error:", e)

except ValueError:
    print("Please enter a valid integer.")

