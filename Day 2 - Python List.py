
# ==================================
# 1. Creating a List
# ==================================

my_list = [1, 2, 3, 4, 5]

print("My List:", my_list)

# Length of list
print("Length:", len(my_list))

# Access elements
print("First element:", my_list[0])
print("Last element:", my_list[-1])
print("Second last element:", my_list[-2])


# ==================================
# 2. Indexing and Slicing
# ==================================

print("\n--- Indexing and Slicing ---")

print(my_list[0])      # First element
print(my_list[2])      # Third element
print(my_list[-1])     # Last element

print(my_list[0:3])    # [1, 2, 3]
print(my_list[1:4])    # [2, 3, 4]
print(my_list[:3])     # [1, 2, 3]
print(my_list[2:])     # [3, 4, 5]
print(my_list[::-1])   # Reverse list


# ==================================
# 3. Adding Elements
# ==================================

print("\n--- Adding Elements ---")

# Add element at the end
my_list.append(6)
print("Append:", my_list)

# Add multiple elements
my_list.extend([7, 8, 9])
print("Extend:", my_list)

# Insert at a specific index
my_list.insert(0, 100)
print("Insert:", my_list)


# ==================================
# 4. Updating Elements
# ==================================

print("\n--- Updating Elements ---")

my_list[0] = 500

print("Updated List:", my_list)


# ==================================
# 5. Removing Elements
# ==================================

print("\n--- Removing Elements ---")

# Remove a specific value
my_list.remove(500)
print("Remove:", my_list)

# Remove element using index
my_list.pop(0)
print("Pop:", my_list)

# Delete element using index
del my_list[0]
print("Delete:", my_list)


# ==================================
# 6. Searching Elements
# ==================================

print("\n--- Searching ---")

numbers = [10, 20, 30, 40, 50, 20]

# Check if element exists
print(30 in numbers)       # True
print(100 in numbers)      # False

# Find index of element
print(numbers.index(30))   # 2

# Count occurrences
print(numbers.count(20))   # 2


# ==================================
# 7. Sorting and Reversing
# ==================================

print("\n--- Sorting ---")

values = [50, 10, 40, 20, 30]

# Sort ascending
values.sort()
print("Ascending:", values)

# Sort descending
values.sort(reverse=True)
print("Descending:", values)

# Reverse current order
values.reverse()
print("Reversed:", values)


# ==================================
# 8. Loop Through List
# ==================================

print("\n--- Looping ---")

for item in numbers:
    print(item)

# Using index and value
for index, value in enumerate(numbers):
    print(f"Index: {index}, Value: {value}")


# ==================================
# 9. List Comprehension
# ==================================

print("\n--- List Comprehension ---")

original = [1, 2, 3, 4, 5]

# Create a new list with squares
squares = [x ** 2 for x in original]

print("Squares:", squares)

# Get only even numbers
even_numbers = [x for x in original if x % 2 == 0]

print("Even Numbers:", even_numbers)


# ==================================
# 10. List Operations
# ==================================

print("\n--- List Operations ---")

list_1 = [1, 2, 3]
list_2 = [4, 5, 6]

# Combine lists
combined = list_1 + list_2
print("Combined:", combined)

# Repeat list
print("Repeated:", list_1 * 2)

# Find minimum and maximum
print("Minimum:", min(combined))
print("Maximum:", max(combined))

# Calculate sum
print("Sum:", sum(combined))

# Clear all elements
list_1.clear()
print("Cleared List:", list_1)
