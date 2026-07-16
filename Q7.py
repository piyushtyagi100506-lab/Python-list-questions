s = input("Enter a string: ")
result = ""

for ch in s:
    if ch not in "aeiouAEIOU":
        result = result + ch

print(result)
