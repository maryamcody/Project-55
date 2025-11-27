#binary to decimal
def binary_to_decimal(n):
    decimal_value = 0
    base = 1
    while n > 0:
        last_digit = n % 10
        n = n // 10
        decimal_value += last_digit * base
        base = base * 2
    return decimal_value
input_binary = int(input("Enter a binary number: "))
decimal_number = binary_to_decimal(input_binary)
print("The decimal equivalent is:", decimal_number)