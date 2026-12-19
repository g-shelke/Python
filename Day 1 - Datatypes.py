
# ==========================================
# 1. Variables and Data Types
# ==========================================

number_1 = 10
number_2 = 20

name = "Sachin"
age = 36
salary = 50000.50
is_developer = True

print("Number 1:", number_1)
print("Number 2:", number_2)

# Check variable data types
print(type(number_1))      # int
print(type(name))          # str
print(type(salary))        # float
print(type(is_developer))  # bool


# ==========================================
# 2. Arithmetic Operators
# ==========================================

print("\n--- Arithmetic Operations ---")

# Addition
print("Addition:", number_1 + number_2)

# Subtraction
print("Subtraction:", number_2 - number_1)

# Multiplication
print("Multiplication:", number_1 * number_2)

# Division (returns float)
print("Division:", number_2 / number_1)

# Floor Division (removes decimal part)
print("Floor Division:", number_2 // 3)

# Modulus (returns remainder)
print("Modulus:", number_2 % 3)

# Exponentiation (power)
print("Power:", number_1 ** 2)


# ==========================================
# 3. Type Casting
# ==========================================

print("\n--- Type Casting ---")

# Integer to String
number_3 = str(number_1)
print(number_3)
print(type(number_3))

# String to Integer
number_4 = int("100")
print(number_4)
print(type(number_4))

# Integer to Float
number_5 = float(number_1)
print(number_5)
print(type(number_5))

# Float to Integer
number_6 = int(25.75)
print(number_6)  # 25 (decimal removed)


# ==========================================
# 4. String Operations
# ==========================================

print("\n--- String Operations ---")

first_name = "Sachin"
last_name = "Shelke"

# String concatenation
full_name = first_name + " " + last_name
print(full_name)

# Convert to uppercase
print(first_name.upper())

# Convert to lowercase
print(first_name.lower())

# String length
print(len(full_name))

# Replace text
print(full_name.replace("Sachin", "Rishabh"))

# Access characters using index
print(first_name[0])   # S
print(first_name[-1])  # n

# String slicing
print(first_name[0:3])  # Sac


# ==========================================
# 5. Comparison Operators
# ==========================================

print("\n--- Comparison Operators ---")

print(number_1 == number_2)  # Equal to
print(number_1 != number_2)  # Not equal to
print(number_1 > number_2)   # Greater than
print(number_1 < number_2)   # Less than
print(number_1 >= 10)        # Greater than or equal
print(number_1 <= 20)        # Less than or equal


# ==========================================
# 6. Logical Operators
# ==========================================

print("\n--- Logical Operators ---")

age = 25
has_experience = True

# AND: Both conditions must be True
print(age >= 18 and has_experience)

# OR: At least one condition must be True
print(age >= 18 or has_experience)

# NOT: Reverses the Boolean value
print(not has_experience)


# ==========================================
# 7. F-Strings
# ==========================================

print("\n--- F-Strings ---")

print(f"Hello {number_1} and {number_2}")

print(f"My name is {first_name} {last_name}")

print(f"My age is {age}")

print(f"Addition result: {number_1 + number_2}")

print(f"Salary: ₹{salary:,.2f}")


# ==========================================
# 8. User Input
# ==========================================

print("\n--- User Input ---")

user_name = input("Enter your name: ")

# Input always returns a string
user_age = int(input("Enter your age: "))

print(f"Hello {user_name}")
print(f"You are {user_age} years old")


# ==========================================
# 9. Conditional Statements
# ==========================================

print("\n--- Conditional Statements ---")

if user_age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")


# ==========================================
# 10. Multiple Conditions
# ==========================================

marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")
