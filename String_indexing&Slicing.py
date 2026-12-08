# Python Indexing
name = "Python"

print(name[0])  # P
print(name[1])  # y
print(name[2])  # t
print(name[3])  # h
print(name[4])  # o
print(name[5])  # n


words = "Python"
print(words[-1])
print(words[-2])
words[-3]

# Slicing
name = "Programming"
print(name[0:4])
print(name[0:5])

word = "Python"

print(word[0:3])  # Pyt
print(word[2:5])  # tho
print(word[1:4])  # yth

# Sentence Analyzer
sentence = input("Enter a sentence: ")

print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Count of a:", sentence.lower().count("a"))
print("Replace spaces:", sentence.replace(" ", "-"))
print("First 5 characters:", sentence[:5])

# Password Analyzer
password = input("Enter your password: ")

has_digit = any(char.isdigit() for char in password)
has_uppercase = any(char.isupper() for char in password)

if len(password) >= 8 and has_digit and has_uppercase:
    print("Strong password")
else:
    print("Weak password")

# Python Indexing
numbers = [10, 20, 30, 40, 50]

print(numbers[0])   # 10
print(numbers[1])   # 20
print(numbers[2])   # 30
print(numbers[-1])  # 50
print(numbers[-2]) # 40

# Indexing
numbers = [10, 20, 30, 40, 50]

print(numbers[0:3])  # [10, 20, 30]
print(numbers[1:4])  # [20, 30, 40]
print(numbers[:3])   # [10, 20, 30]
print(numbers[2:])   # [30, 40, 50]
print(numbers[::-1]) # Reverse list

# Find Middle Three Elements
numbers = [10, 20, 30, 40, 50, 60, 70]
middle = len(numbers) 
result = numbers[middle - 1: middle + 2]
print(result)

# Reverse Alternate Elements
numbers = [10, 20, 30, 40, 50, 60, 70, 80]
result = numbers[::-2]
print(result)

# Extract First and Last 3 Elements
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]

first_three = numbers[:3]
last_three = numbers[-3:]
print("First three:", first_three)
print("Last three:", last_three)

#
name = "PROGRAMMING"

reversed_name = name[::-1]
print(reversed_name)

# Rotate List by 2 Positions
numbers = [10, 20, 30, 40, 50, 60]

rotated_list = numbers[-2:] + numbers[:-2]

print("Original List:", numbers)
print("Rotated List:", rotated_list)