
numbers = [10, 20, 30, 40, 50]

i = int(input("Enter first index: "))
j = int(input("Enter second index: "))

if i < len(numbers) and j < len(numbers):
    numbers[i], numbers[j] = numbers[j], numbers[i]
    print("After swapping:", numbers)
else:
    print("Invalid index")