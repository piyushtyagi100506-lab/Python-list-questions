s = input("Enter a string: ")

count = 0

for ch in s[:4]:
    if 'A' <= ch <= 'Z':
        count += 1

if count >= 2:
    print(s.upper())
else:
    print(s)
