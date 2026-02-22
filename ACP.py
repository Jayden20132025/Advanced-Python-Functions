# 1. Take a number from the user and create lists of odd and even numbers under it

num = int(input("Enter a number: "))

odd_numbers = [i for i in range(1, num) if i % 2 != 0]
even_numbers = [i for i in range(1, num) if i % 2 == 0]

print("Odd numbers under", num, ":", odd_numbers)
print("Even numbers under", num, ":", even_numbers)


# 2. Create a list of fruits and capitalize the first letter of each

fruits = ["apple", "banana", "mango", "orange", "grapes"]

capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("Original fruits list:", fruits)
print("Capitalized fruits list:", capitalized_fruits)