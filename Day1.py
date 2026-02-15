# Day 1 Challenge: The "Input Validator"
# Write a script that does the following to prove you understand types and input:

# Ask the user for their Name and Year of Birth.

# Calculate their age.

# Store their info in a Dictionary (Mutable).

# Print a message using an f-String: "Hello [Name], you are [Age] years old."

# Hard Constraint: You must handle the error if the user types "twenty" instead of "1990" (Use try/except).

name = input("Please enter your name: ")
try:
   year_Of_birth = int(input("Enter the year in which you born: "))
   age = 2026 - year_Of_birth
   info = {
      "User _name" : name,
      "User_Age" : age
   }
   print(f"Hello your name is {name} and you are {age} years old")
except value_error:
   print("the entered value is not correct")