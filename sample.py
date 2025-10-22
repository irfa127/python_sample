
# 1. Write a function to split a given string on hyphens (-) and display each substring on a new line.
# You must:
# - Solve it using an inbuilt function (split()).
# - Solve it without using any inbuilt split functions — by using loops and conditions.
# Given:
# sentence = "Emma-is-a-data-scientist"
# Expected Output:
# Emma
# is
# a
# data
# scientist

a="Emma-is-a-data-scientist"
b=a.split("-")
for i in b:
    print(i)

# without using inbuild
a="Emma-is-a-data-scientist"
tem=""
for i in a:
    if i =="-":
        print(tem)
        tem=""
    else:
        tem=tem+i    

# Write a Python program to reverse a given string in two ways:
# - Using an inbuilt function or slicing
# - Without using any inbuilt functions/Slicing
# Given:
# str1 = "Python"
# Expected Output:
# nohtyP
        
a="Python"
print(a[::-1])

a="python"
tem=""
for i in a:
    tem=i+tem
print(tem)

# 3. Write a Python program to count the number of consonants in a given string.
# Input:
# Hello World
# Output:
# Number of consonants: 7

a="Hello World"
vowels = "aeiouAEIOU"
count=0
b=a.split()
for i in b:
    for j in i:
        if j not in vowels:
            count = count+1
print("Number of consonants:", count)


# 4.  Write a Python program to remove all spaces from a given string.
# Input:
# Python is awesome
# Output:
# Pythonisawesome


# a="Python is awesome"
# b=a.strip("")
# print(b)


a = "Python is awesome"
result = ""

for i in a:
    if i != " ":         
        result = result + i

print(result)

a = "Python is awesome"
output = "".join(a.split())
print(output)


# 5. Write a Python program that asks the user to enter a password and checks if it is strong. A password is considered strong if:
# It has at least 8 characters and  atleast one special character (!@#$%^&*).
# Print whether the password is strong or not.
# Input:
# Password: my@password
# Output:
# Password is strong
# Input:
# Password: python123
# Output:
# Password is not strong
