def shutdown(user_input):
    if user_input == "Yes":
        print("Shutting down...")
    elif user_input == "no":
        print("Aborting shut down...")
    else:
        print("Sorry.")

user_choice = input("Do you want to shut down? (Enter 'Yes' or 'no'): ")

shutdown(user_choice)