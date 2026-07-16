s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

new1 = s2[:2] + s1[2:]
new2 = s1[:2] + s2[2:]

print(new1, new2)
