n = int(input("Enter number of elements: "))
numbers = []

for i in range(n):
    numbers.append(int(input(f"Enter element {i+1}: ")))

product = 1
for num in numbers:
    product *= num

print("Product:", product)