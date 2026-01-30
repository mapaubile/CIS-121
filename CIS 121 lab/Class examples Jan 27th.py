'''
num_of_units = 1
max_num_of_units = -1
while num_of_units <= 300:

    if num_of_units <= 100:
        price = 3.99
    else:
        if num_of_units <= 300:
            price = 2.99
        else:
            price = 1.99

total_cost = price * num_of_units
#print(f'price per unit = {price}')
#print(f'total cost = {total_cost}')
#print(f'the cost of {num_of_units} is {round(total_cost, 2)}')
if total_cost <= 400 and num_of_units:
        max_num_of_units = num_of_units
num_of_units = num_of_units + 1
print(f' the max units for $400.00 is {max_num_of_units}')
'''
'''

#While loops(inclusively)
#Print all of the even numbers between 5 and 100
number = 5
while number <= 100:
    if number % 2 == 0:
         print(number)
    number = number + 1 #number += 1
'''
#Jan 29th
'''
x=4
x= x + 1 #is the same as x += 1
x = x * 2 # x *= 2
'''
'''
#add up all the numbers between 7 and 50 ( inclusively)
num = 7
total = 0

while num<= 50:
    total += num
    num += 1
print(f'Total = {total}')
'''
#add up all the odd numbers between 7 and 50 ( inclusively)
num = 8
total = 0

while num < 50:
    if num % 2 == 1:
        total += num
    num += 1
print(f'Total = {total}')     

 