s = input("Enter a string: ")
result = ""

for ch in s:
    if 'a' <= ch <= 'z':
        result = result + chr(ord(ch) - 32)
    elif 'A' <= ch <= 'Z':
        result = result + chr(ord(ch) + 32)
    else:
        result = result + ch

print("Changed string:", result)
