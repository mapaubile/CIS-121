user_age = int(input("What is your age:"))

if user_age < 3:
    ticket_price = 0
else:
    if user_age < 18:
        ticket_price = 10 
    else: 
        if user_age >= 65:
            ticket_price = 15
        else:
            ticket_price = 20

military_service = input("Are you a member of the military? (y/n):")

if military_service == "y":
    ticket_price = ticket_price - 5


print(f'The price is {ticket_price}')