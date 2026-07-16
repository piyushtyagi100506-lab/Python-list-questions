name = input("Enter full name: ")

parts = name.split()

for i in range(len(parts)-1):
    print(parts[i][0].upper() + ".", end="")

print(parts[-1])
