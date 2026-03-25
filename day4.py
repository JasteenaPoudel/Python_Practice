''' Conditional Statements & Operators'''
ingredient = "sugar"

if ingredient == "sugar":
    print("Sweet ingredient!")
else:
    print("Not sweet")

# Check if a number is positive, negative, or zero.

# Ask user for age and print "Adult" if ≥18 else "Minor".

num = int(input("enter a number : "))

if(num>0):
    print("Its a poitive number")
elif(num<0):
    print("Its a negative number")
else:
    print("Its Zero")


age = int(input("Enter You age: "))

if (age >=18):
    print("You are an adult")
else:
    print("You are minor")


# Checking Equality
a = 10
b = 20

if a == b:
    print("Equal")
else:
    print("Not equal")

'''
Compare two strings "apple" and "Apple" and print if they are the same.

Check if a number is divisible by 5.
'''

stg_1= "apple"
stg_2 = "Apple"

if stg_1 == stg_2:
    print("Both are equal")
else:
    print("Both string are different")


divis_5=int(input("Enter a number"))

if (divis_5 % 5 == 0):
    print("It is dividible by 5")
else:
    print("It is not divisible by 5")


# second method
divi = float(input("Enter a number: "))

if divi.is_integer() and int(divi) % 5 == 0:
    print("It is divisible by 5")
else:
    print("It is not divisible by 5")

# for loop
'''for item in sequence:
    # do something with item
    print(item)'''

# item → a variable that takes each element of the sequence one by one

# sequence → list, tuple, string, or dictionary

fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)

'''Add another fruit and print the list.

Change the variable name from fruit to item.'''

fruits = ["apple", "banana", "mango"]


fruits.append("Dragon_Fruit")

for item in fruits:
    print(fruits)

# For conditional inside loop
# part2_conditional_loop.py
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    if fruit == "banana":
        print("Found a banana!")
    else:
        print(fruit)

for fruits in fruits:
    if fruit == "mango":
        print("Found mango!")
    else:
        print(fruit)