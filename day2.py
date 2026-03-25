fruits = ["apple", "banana", "cherry"]
print(fruits)

# Create a list of your 3 favorite foods and print it.

foods=["Kathi_roll","Home_made_burger","Plain_Chapati"]
print(foods)


my_list = ["Alice", 25, True, 5.6]
print(my_list)

# Create a list with your name, age, favorite number, and if you like Python.

my_own_list=["Jasteena", 19 , 3 , True]
print(my_own_list)


matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(matrix)

# Create a list of 2 lists: one with your favorite fruits, one with your favorite numbers.

fruts_numbers = [["Apple","Dragonfruit","Kiwi","Papaya"],[1, 3 , 5, 9]]
print(fruts_numbers)


fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # apple
print(fruits[2])  # cherry


# Print the first and last item of your favorite foods list.
foods=["Kathi_roll","Home_made_burger","Plain_Chapati"]
print(foods[0])
print(foods[-1]) # print the last item

fruits = ["apple", "banana", "cherry"]
fruits[1] = "blueberry"
print(fruits)

# Change your first favorite food to something else.
foods=["Kathi_roll","Home_made_burger","Plain_Chapati","momo","paneer_chilli"]
foods[0]="Pizza"
print(foods)

numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])   # [20, 30, 40]
print(numbers[:3])    # [10, 20, 30]
print(numbers[::2])   # [10, 30, 50]

# Slice your favorite foods list to get the last two items.
print(foods[3:])

matrix = [[1,2,3], [4,5,6], [7,8,9]]
print(matrix[1][2])  # 6

# Print the first item of your second list in your list of lists from step 3.
fruts_numbers = [["Apple","Dragonfruit","Kiwi","Papaya"],[1, 3 , 5, 9]]
print(fruts_numbers[1][0])

fruits = ["apple", "banana", "cherry"]
fruits[0] = "mango"
print(fruits)

# Replace your second favorite food.
foods[1]="chowmin"
print(foods)

fruits = ["apple", "banana"]
fruits.extend(["cherry", "date"])
print(fruits)

# Add two more foods to your list.
foods.extend(["Biryani","Paneerfry"])
print(foods)

fruits = ["apple", "banana", "cherry"]
del fruits[1]
print(fruits)

# Delete the last food from your list.
del foods[-1]
print(foods)

# Create a list with strings, numbers, booleans, and another list inside.

# Access the nested list and print one of its elements.
my_lists=["Jasteena", 19, True , [3,5,9]]

print("Full list :",my_lists)

nested_lists= my_lists[3]
print("Nested Lists:", nested_lists)

print("First element of nested list :", nested_lists[0])