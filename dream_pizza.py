# ----- Dream Pizza: Standard 2.7: AS91896 -----
'''
Assessment AS91896

The purpose of this program is to provide a computerized pizza ordering system
that is used for the phone operator to enter customer order details.

Due date: 1 May 2026
'''

from easygui import *

DELIVERY_FEE = 3

# --- Display Pizza Menu Function ---
'''
Pizza menu shown as output and menu data returns.
I used dictionary that has tuples containing pizza names and prices.
Numbers before semicolons are key-values that corresponds with the aligned values in tuples.
This updates like price changes for example can be easily modified with dictionary use.
'''

def display_menu():

    # A popup message window helps with user-friendly menu display.
    # So that it helps the operator identify pizza options much easier.    
    msgbox('''
===== Here's Our Dream Pizza Menu =====

Regular Pizzas [$8.50]

[1] = Pepperoni 
[2] = Cheesy Garlic 
[3] = Meat Lovers 
[4] = Vegetarian 
[5] = Supreme 
[6] = Hawaiian 

Gourmet Pizzas [$13.50]

[7] = Fig and Prosciutto
[8] = Garlic Prawn
[9] = Chicken Alredo
[10] = Egg Florentine
[11] = Capricciosa
[12] = Margherita

Delivery fee [$3.00]
''', title = 'Dream Pizza Menu')
    
    # Storing pizza menu options and its prices into a dictionary
    # Keys = Numbers for the operator to enter the pizza choices effectively
    # Values = pizza name and price inside '()s'/tuples
    pizza_menu = {
    '1':('Pepperoni', 8.5),
    '2':('Cheesy Garlic', 8.5),
    '3':('Meat Lovers', 8.5),
    '4':('Vegetarian', 8.5),
    '5':('Supreme', 8.5),
    '6':('Hawaiian', 8.5),
    '7':('Fig and Prosciutto', 13.5),
    '8':('Garlic Prawn', 13.5),
    '9':('Chicken Alfredo', 13.5),
    '10':('Egg Florentine', 13.5),
    '11':('Capricciosa', 13.5),
    '12':('Margherita', 13.5),
    }
    
    return pizza_menu

# --- Delivery Service Function ---
'''
Finding out if the order is for delivery or pickup.
This function can help improve program structure
because it helps with better structure organization.
'''

def delivery_service():
    while True:
        # Asks operator if the customer's order is for pickup or delivery.
        # I used buttons as a quicker and safer (crash proof) way to enter 1 out of 2 options.   
        delivery_choice = buttonbox(
            'Hello there, order for pick up or delivery?',
            choices = ['Pick up','Delivery','Cancel'],
            title = 'Delivery Service')
        
        #  Prevents accidental orders by offering an option to cancel.
        if delivery_choice == 'Cancel':
            
            # Clarification about cancellation.
            cancel_confirmation = buttonbox(
                'Are you sure?',
                choices = ['Yes','No'],
                title = 'Confirm')
                
            # Program ends once confirmed.
            if cancel_confirmation == 'Yes':
                msgbox('No worries! See you next time.',
                       title = 'Exit')
                exit()
                
            # Go back to asking which delivery service.      
            else:
                continue
                    
        return delivery_choice
    
# --- Customer Name Input Function ---
'''
Receiving and validating customer name input.
Repeatedly asks to enter valid input with a loop - checking name input
is not cancelled (None), not empty, and only contains alphabetic characters and
right amount of spaces. Afterwards, formats with title case for consistency.
This ensure valid information is stored for display.
'''

def name_input():
    while True:

        # Receiving customer name input
        name = enterbox('Please enter customer name: ',
                        title = 'Customer Name')
        
        # Will ask the operator to try again because the name cannot be empty.
        # Without input, program will not continue and will keep asking for valid input.
        if name is None: 
            msgbox('Customer name cannot be empty. Please try again.',
                   title = 'Name Error')
            
        # Entering a name with any other type of character will ask the user to enter only alphabetic characters (letters).
        # Any extra spaces will be fixed with the right amount of space.
        elif name.strip() == '' or not name.replace(' ', '').isalpha():
            msgbox('Please enter only letters.',
                   title = 'Name Error')

        else:
            # Helps with proper formatting for consistency.
            # All the letters are turned lowercased to easily capitalize the name.
            # Overall producing a name that has been validated and formatted.
            lower_name = name.lower()
            validated_name = lower_name.title()
            customer_name = validated_name
            
            return customer_name
        
# --- Address Input Function ---
'''
Receiving and validating address input by repeatedly asking to enter valid input
with a loop - checking that address input is not cancelled (None), not empty,
amd contains street name and number. Afterwards, help format by removing unwanted space.
This ensures the address is valid and realistic for delivery purposes.
'''

def address_input():
    while True:

        # Receiving address to deliver to input.
        address = enterbox('Please enter the address to deliver to: ',
                    title = 'Customer Address')
        
        # Will ask the operator to try again because the address cannot be empty.
        # Without input, program will not continue and will keep asking for valid input.
        if address is None:
            msgbox('Address cannot be empty. Please try again.',
                    title = 'Address Error')
            
        elif address.strip() == '':
            msgbox('Address cannot be left blank. Please try again.')
            
        # Making sure that the address contains street number (numbers)
        elif not any(char.isdigit() for char in address):
            msgbox('Address must include a street number. Please try again',
                    title = "Address Error")
            
        # Making sure that the address contains street name (letters)
        elif not any(char.isalpha() for char in address):
            msgbox('Address must include a street name. Please try again',
                   title = "Address Error")
            
        # Removing unnecessary spaces for a better/tidy address format.
        else:
            return address.strip()
        
# --- Phone Number Input ---
'''
Receiving and validating phone number input by repeatedly asking to enter valid input with a loop - checking
that address input is not cancelled (None), not empty, and only contains space, dashes, and numbers.
Afterwards, formats by removing unneccessary space and keeping display consistent by removing
the "-". This ensures phone numbers are stored in a numeric format for consistency in display.
'''

def phone_num_input():
    while True:

        # Receiving phone number input.
        phone_num = enterbox('Please enter customer phone number: ',
                             title = 'Phone Number')
        
        # Will ask the operator to try again because the phone number cannot be empty.
        # Without input, program will not continue and will keep asking for valid input.
        if phone_num is None:
            msgbox('Phone number cannot be empty. Please try again.',
                   title = 'Phone Number Empty Error')

        phone_num = phone_num.strip()

        if phone_num == '':
            msgbox('Phone number cannot be left blank. Please try again.',
                   title = 'Phone Number Blank Error')
            
        # Removing the formatting characters for data storage consistency (easier to check).
        tidy_phone_num = phone_num.replace(' ', '').replace('-', '')
        
        # Making sure that only number values remain.
        if not tidy_phone_num.isdigit():
            msgbox('Please enter only numbers, spaces, and dashes.',
                   title = 'Phone Number Character Error')
            
        else:
            # 1) After validating the phone number through the "tidy_phone_num" variable...
            # 2) Once the value in that variable is valid...
            # 3) Phone number becomes that validated variable.
            # Why: "phone_num" is more concise and effective to use than "tidy_phone_num".
            phone_num = tidy_phone_num
            
            return phone_num
        
# --- Taking Order Function ---
'''
Receiving and validating order (pizza) amount and pizza choices by
validating the quantity input for the order amount through a loop.
Menu is displayed before making each choice, and validates pizza choices.
This prevents uncontrolled order sizes and making sure that the choices are valid.
'''

def take_order(pizza_menu):
    while True:

        # Receiving order amount input. 
        order_amount = enterbox(
            'How many pizzas will you be ordering? (1 to 5 only): ',
             title = 'Order Amount')
        
        # Will ask the operator to try again because the order amount cannot be empty.
        # Without input, program will not continue and will keep asking for valid input.
        if order_amount is None:
            msgbox('You have not entered a number. Please enter a number from 1 to 5.',
                   title = 'Amount Error')
        try:
            # Making sure that the limit of 1 to 5 pizzas has been enforced.
            order_amount = int(order_amount)
            if order_amount < 1 or order_amount > 5:
                msgbox('Please enter a number from 1 to 5.',
                       title = 'Amount Error')          
            else:
                break
        except:
            msgbox('You have not entered a number. Please try again.',
                   title = 'Error')
            
    # Acts like an empty page will have pizza choices written on it (stored).
    order = []

    # Ensures that each pizza is chosen one by one.
    for i in range(order_amount):
        while True:

            # Pizza menu is displayed every time (before inputting pizza choice).
            # Assists the operator with easy recall.
            display_menu()
            choice = enterbox(f"Enter your pizza choice #{i+1}: ",
                              title = 'Choice')
            
        # Will ask the operator to try again because the order choice cannot be empty.
        # Without input, program will not continue and will keep asking for valid input.
            if choice is None:
                msgbox('Please enter a choice (The number/s that matches with your order/s)',
                       title = 'Error')
                
            # Validating if choices does exist in pizza menu dictionary.
            elif choice.strip() not in pizza_menu:
                msgbox('Invalid choice. Only enter numbers from 1 to 12.',
                       title = 'Error')
                
            else:
                # Storing validated choice/s to be processed later on.
                order.append(choice.strip())
                break     
              
    return order

# --- Calculation Function ---
'''
Calculating total costs of all the pizza ordered by going through
the selections of pizza (calculating), retrieves pizza prices for
calculation, and will add delivery fee when appplicable.
This makes it easier to update pricing rules when
pricing logic and input logic are separated
because it's easier to read and maintain.
'''

def calculation(pizza_menu, delivery_choice, orders):

    # Sets the intial total cost of the order 
    total = 0.0

    # Iterating through the selected pizzas and its prices to be added altogether.
    for choices in orders:
        name, price = pizza_menu[choices]
        total += price
        
    # Adding $3 into order total as delivery fee    
    if delivery_choice == 'Delivery':
        total += DELIVERY_FEE
        
    # $3 will not be added if order is for pick up
    return total

# --- Summarizing Order Function ---
'''
Formatted summarized output of the customer's pizza order by displaying different
formats depending on whether order is for delivery or not. This rovides operator
with clarified and clear details. Reducing mistakes and improve usability.
'''

def order_display(pizza_menu, delivery_choice, customer_name, address, phone_num,  orders, total):

    # Initial order summary that will be added on with info
    order_summary = ''

    # Each pizza choice will be looked at and written down
    for choices in orders: 
        name,price = pizza_menu[choices]
        order_summary += f'{name} - ${price:.2f}\n'
        
    # Delivery order summary display.
    if delivery_choice == 'Delivery':

        # Shows full details. Especially includes address and phone number.   
        order_summary = msgbox(f'''

=== Dream Pizza Order Summary ===

Customer: {customer_name}
Address: {address}
Phone: {phone_num}

Pizzas ordered:

{order_summary}

Order for: Delivered
Total: ${total:.2f}

''')

    # Pickup order summary display.
    elif delivery_choice == 'Pick up':

        # Shows some details. Does not include address and phone number.
        order_summary = msgbox(f'''

=== Dream Pizza Order Summary ===

Customer: {customer_name}

Pizzas Ordered:

{order_summary}

Order for: Pick up
Total: ${total:.2f}

''')
    
    return order_summary

# ----- Main Order Summary Function -----
'''
Combines all the functions into an organized flow of the pizza ordering system by calling
each function in a sequence to perform each task of the ordering program.
This keeps maintanance and updates organized as the main control of the program.
'''

def main_program():

    # Displays welcome message.
    msgbox("Welcome to Dream Pizza's Ordering System!", title = 'Welcome')
    
    # Display and retrieve pizza menu.
    pizza_menu = display_menu()
    
    # Asks operator if order will be picked up or delivered.
    delivery_choice = delivery_service()
    
    # Asks to enter customer's name.
    customer_name = name_input()
    
    # Additional details are required for delivery.
    if delivery_choice == 'Delivery':
        
        # Address 
        address = address_input()
        
        # Phone Number 
        phone_num = phone_num_input()
        
    # Additional details are not required for pick up.
    else:
        address = 'N/A'
        phone_num = 'N/A'

    # Collects pizza choices.
    order = take_order(pizza_menu)
    
    # Calculation of total costs of order.
    total = calculation(pizza_menu, delivery_choice, order)

    # --- Order Summary display ---
    # Display finalized summary of pizza order
    order_display(pizza_menu, delivery_choice,
                  customer_name, address, phone_num,
                  order, total)

# --- Running Program ---
'''
Operator can retake or modify the customer's order through this loop.
The Main program function will be continously called until order stops being retaken.
This allows multiple corrections or orders can enhance user experiennce because
restarting manually is not required (provides convenient automation).
'''

while True:
    main_program()
    
    # Asks if the order will be changed or not
    repeat = buttonbox(
        'Would you like to change your order?',
        choices = ['Yes', 'No'],
        title = 'Confirm')

    # "!= 'Yes'" is the same as "Not equal to 'Yes'" and "Is 'No'"
    # Since is opposite of 'Yes', the program will end and consider the order done.
    if repeat != 'Yes':
        msgbox('''
Thank you for using Dream Pizza's ordering system.
Order coming right up!
''', title = 'Order Placed')
        break
    
    # When 'Yes' is selected, the program will reset back to start.
    else:
        msgbox("Order Cancelled. No worries! Let's place another order.",
                  title = 'Reorder')
          
