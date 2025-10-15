# Define a shutdown function
def shutdown(status):
    if status.lower() == "yes":
        return "Shutting down..."
    elif status.lower() == "no":
        return "Shutdown aborted!"
    else:
        return "Invalid input! Please enter 'yes' or 'no'."

# Take input from user
user_input = input("Do you want to shut down? (yes/no): ")

# Display the result
print(shutdown(user_input))
