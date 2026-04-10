from sys import exit

numbers_tuple = None # Initialize numbers_tuple variable to None. This will be set based on user input for the selected mode.
while True:
    mode = display_main_menu() # Menu options: 1: Addition, 2: Subtraction, 3: Multiplication, 4: Division, 5. Exit.  Return the mode based on user selection. 
    if mode == 5: # Exit
        print("Exiting the calculator. Goodbye!")
        break

    get_user_input() # Display current mode. Get user input for the selected mode. Return a tuple of numbers to be used for the calculation.

    get_results(numbers_tuple) # Perform the calculation based on the selected mode and the user input numbers. Return the result.

    display_results() #

exit() # Exit the program.