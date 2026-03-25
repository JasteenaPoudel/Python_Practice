# Print "Found mango!" if the fruit is "mango".

# Add "orange" to the list and test it.

# part2_conditional_loop.py
fruits = ["apple", "banana", "mango"]

fruits.append("orange")

print(fruits)
for fruit in fruits:
    if fruit == "mango":
        print("Found a mango")
    else:
        print(fruit)