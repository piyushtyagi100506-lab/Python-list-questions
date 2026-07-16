s = input("Enter a string: ")
result = ""

for ch in s:
    if ch == " ":
        result = result + "#"
    else:
        result = result + ch

print(result)
