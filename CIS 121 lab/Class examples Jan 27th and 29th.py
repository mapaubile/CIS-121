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

#add up all the odd numbers between 1 and 7 ( inclusively)
'''
num = 2
total = 0

while num < 7:
    if num % 2 == 1:
        total += num
    num += 1
print(f'Total = {total}')  
'''
'''
#or with a for loop
total = 0
for number in range(2,7):
    if number % 2 == 1:
        total +=number
print(f'total = {total}')
'''
#let's ask the user for a number until they type stop. Once they do 
#report the sum of the numbers they entered
total = 0
done = False
while not done:
    user_input =int(input ("enter a number :"))
    if user_input == 'stop':
         donre = True
    else:
         user_number = int(user_input)
         total += user_number
print(f'Total = {total}')
'''
number = 6 
while number <= 100:
    print(number)
    number += 2

#help(range)
for number in range(5,100 +1):
    if number % 2 == 0:
        print(number)

for number in range(6, 100+1, 2):
    print(number)
'''
   
 