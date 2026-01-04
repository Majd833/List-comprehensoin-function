limit = int(input("Enter a limit: "))
odd_numbers = [x for x in range(limit) if x % 2 != 0]

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print(odd_numbers)
print(capitalized_fruits)