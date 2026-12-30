# 01. Basic printing
print("Hello World")
print(100)
print(10.5)
print(True)
print(None)


# 02. Printing variables
name = "Ahushan"
age = 22

print(name)
print(age)
print(name, age)


# 03. Multiple values
print("Name:", name, "Age:", age)


# 04. Separator (sep)
print("Python", "AI", "ML", sep=" | ")
print(17, 12, 2026, sep="-")
print("A", "B", "C", sep="")


# 05. End parameter
print("Hello", end=" ")
print("World")

print("Loading", end="...")
print("Completed")


# 06. Escape characters
print("Hello\nWorld")        # New line
print("Name\tAge")           # Tab
print("Hello\\World")        # Backslash
print("He said \"Hello\"")   # Double quote
print('It\'s Python')        # Single quote


# 07. Raw strings
print(r"C:\Users\Python")


# 08. Multiline printing
print("""
Name: Ahushan
Language: Python
Goal: AI Engineer
""")


# 09. String concatenation
print("Name: " + name + ", Age: " + str(age))


# 10. Modulo formatting
print("Name: %s, Age: %d" % (name, age))


# 11. Format method
print("Name: {}, Age: {}".format(name, age))
print("{1} {0}".format("Python", "Learn"))
print("{name} - {age}".format(name=name, age=age))


# 12. F-string
print(f"Name: {name}, Age: {age}")


# 13. Expressions
print(10 + 20)
print(10 > 5)
print(len("Python"))
print(f"Total: {10 * 5}")


# 14. Number formatting
pi = 3.14159265

print(f"{pi:.2f}")        # Decimal precision
print(f"{pi:.4f}")
print(f"{1000000:,}")     # Thousands separator
print(f"{0.85:.1%}")      # Percentage
print(f"{42:05d}")        # Zero padding
print(f"{255:b}")         # Binary
print(f"{255:o}")         # Octal
print(f"{255:x}")         # Hexadecimal
print(f"{1000000:e}")     # Scientific notation
print(f"{100:+d}")        # Explicit sign


# 15. Text alignment
print(f"{'Python':<15}")   # Left
print(f"{'Python':>15}")   # Right
print(f"{'Python':^15}")   # Center
print(f"{'Python':=^15}")  # Custom filling


# 16. Printing collections
numbers = [10, 20, 30]
values = (10, 20, 30)
unique = {10, 20, 30}
user = {"name": "Ahushan", "age": 22}

print(numbers)
print(values)
print(unique)
print(user)


# 17. Unpacking
print(*numbers)
print(*numbers, sep=" - ")
print(*user)
print(*user.values())
print(*user.items())


# 18. Debugging with f-string
x = 10
y = 20

print(f"{x=}")
print(f"{y=}")
print(f"{x + y=}")


# 19. String representation
text = "Hello\nWorld"

print(f"{text!s}")  # str()
print(f"{text!r}")  # repr()
print(f"{text!a}")  # ascii()


# 20. Printing into a file
with open("output.txt", "w") as file:
    print("Hello Python", file=file)


# 21. Standard output and error
import sys

print("Success", file=sys.stdout)
print("Error", file=sys.stderr)


# 22. Flush
import time

for i in range(1, 6):
    print(i, end=" ", flush=True)
    time.sleep(0.5)

print()


# 23. Return value
result = print("Hello")
print(result)  # None


# Complete syntax:
# print(*objects, sep=" ", end="\n", file=None, flush=False)