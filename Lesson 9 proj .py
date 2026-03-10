# ------------------------------------------------------------
# Program: Count the number of digits in a number
# This program asks the user to enter a number and then
# calculates how many digits are present in that number.
# Example: 12345 → 5 digits
# ------------------------------------------------------------


# Step 1: Take input from the user
num = int(input("Enter a number: "))


# Step 2: Create a counter variable
count = 0


# Step 3: Use a temporary variable

temp = abs(num)


# Step 4: Count digits using a loop
# The loop runs until the number becomes 0
while temp > 0:

    # Remove the last digit of the number
    # Example: 1234 → 123
    temp = temp // 10

    # Increase the digit counter by 1
    count += 1


# Step 5: Display the result
# Print the original number and the total digits counted
print("The number of digits in", num, "is:", count)