numbers = []
while True:
    n = input("Enter number: ")   
    if n == "":
        break   
    numbers.append(int(n))
numbers.sort(reverse=True)
print("Top 5 numbers:")
for num in numbers[:5]:
    print(num)