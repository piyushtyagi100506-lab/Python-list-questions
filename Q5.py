s = input("Enter a string: ")
pos = int(input("Enter position: "))

result = ""

for i in range(len(s)):
    if i != pos:
        result = result + s[i]

print("New string:", result)
