# While Loop
# Own condition 
# With the while loop we can execute a set of statements as long as a condition is true.

# While Condition
# Build a counter that counts from 1 to 5 using a while loop.

# counter = 1 # Initialize counter variable (i)
# while counter <= 10: # While loop condition
#     print(counter) # Print the current value of counter
#     counter += 1 # Increment counter by 1 (update counter variable)


# Keep asking "Do you agree?" until user type "yes"

# while answer != "yes":
#     answer = input("Do you agree? (yes/no): ") # Prompt user for input
# print("Thank you for agreeing!") # Print message after user agrees

# While True

while True:
    answer = input("Do you agree? (yes/no): ") # Prompt user for input
    if answer == "yes": # Check if user agrees
        print("Thank you for agreeing!") # Print message after user agrees
        break # Exit the loop
    elif answer == "no": # Check if user disagrees
        print("Please reconsider.") # Print message if user disagrees
    else: # Handle invalid input
        print("Invalid input. Please type 'yes' or 'no'.") # Print message for invalid input
