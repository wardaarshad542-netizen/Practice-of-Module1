"""
Module 1 - Python Practice Programs
-------------------------------------
Covers: Variables, Loops, Functions, Lists
"""

# ---------- 1. Variables ----------
name = "Warda"
age = 21
is_student = True

print("----- Variables -----")
print("Name:", name)
print("Age:", age)
print("Is student:", is_student)
print()


# ---------- 2. Loops ----------
print("----- For Loop (0 to 4) -----")
for i in range(5):
    print(i)
print()

print("----- While Loop (0 to 4) -----")
count = 0
while count < 5:
    print(count)
    count += 1
print()


# ---------- 3. Functions ----------
def greet(person_name):
    return "Hello, " + person_name

print("----- Function -----")
print(greet("Warda"))
print()


# ---------- 4. Lists ----------
fruits = ["apple", "banana", "cherry"]

print("----- Lists -----")
print("First fruit:", fruits[0])
fruits.append("mango")
print("After adding mango:", fruits)
print()


# ---------- 5. Combined Program: Average Calculator ----------
def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

scores = [85, 92, 78, 90, 88]
print("----- Combined Practice: Average Calculator -----")
print("Scores:", scores)
print("Average score:", average(scores))
