# Example
name = "Jasteena"
print(name.upper())     # All uppercase
print(name.lower())     # All lowercase
print(name[0:4])        # Slicing → first 4 characters
print(len(name))        # Length of string


# Create a string for your favorite city and print: uppercase, lowercase, first 3 letters, and its length.
fav_city = 'Bhairahawa'
print(fav_city.upper())
print(fav_city.lower())
print(fav_city[0:4])
print(len(fav_city))
print(type(fav_city))

poem = """Roses are red,
Violets are blue,
Python is fun,
And so are you."""
print(poem)

# Write a 3-line message about yourself and print it.

message= '''My name is Jasteena Poudel.
  I read in Butwal Multiple Campus.
  I am learning Python'''
print(message)

text = "Jasteena"
new_text = text.replace("j", "M")
print(new_text)  # Masteena

# Replace a letter in your name or city with another letter.
new_city = fav_city.replace("B", "H")
print(new_city)

# create a dictionary having name,age,favourite_languagr
personal_detail ={
    "name" : "Jasteena",
    "age ": 19,
    "favourite_lang" : "Nepali"
 }

print(personal_detail)

fruits = ["apple", "banana", "mango"]

print(fruits[0])
print(fruits[1:3])

# create a list of 5 foods print:first food,last food first 3 food
# i have already done it


# for dictionary

student = {
    "name": "Jasteena",
    "age": 19,
    "city": "Butwal"
}

print(student["name"])

# Practice task
"""Create a dictionary with:

name

age

favorite_language

Then:

print the name

update age

add "country": "Nepal" """

details = {
    "name" : "Jasteena Poudel",
    "age" :19,
    "fav_lang" : "Nepali"
}
# to update two methods
print(details["name"])
details["age"] = 25
print(details["age"])

details.update({"age":26})
print(details)

#  to add two methods 

details["country"]= "Nepal"
print(details)


student.update({"country": "Nepal"})

# Add many values
# dictionary.update({.,.,.})


'''A tuple is a collection of items that is:

Ordered

Immutable (cannot be changed after creation)'''
# for tuple
numbers = (1, 2, 3)

print(numbers[1])

fav_num =(3,5,9)
print(fav_num[1])


'''2 Sets
What is a Set?

A set is a collection that:

. Does not allow duplicates

. Is unordered

. Is mutable'''


nums = {1,2,2,3,4}

print(nums)

nums.add(5)
nums.remove(2)

print(nums)

# Create set with repeated numbers

# Add a number

# Remove a number

repeat_num ={1,2,3,4,5,3,2,1}
print(repeat_num)

repeat_num.add(6)
repeat_num.remove(2)
print(repeat_num)