# Sample Python Code Examples

# 1. Simple Function
def greet(name):
    """Greet a person by name."""
    return f"Hello, {name}!"

print(greet("Alice"))

# 2. List Comprehension
numbers = [1, 2, 3, 4, 5]
squared = [x ** 2 for x in numbers]
print(f"Squared numbers: {squared}")

# 3. Class Definition
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"My name is {self.name} and I'm {self.age} years old."

person = Person("Bob", 30)
print(person.introduce())

# 4. Dictionary Operations
student = {"name": "Carol", "grade": "A", "score": 95}
print(f"Student: {student['name']}, Score: {student['score']}")

# 5. File Handling
def read_file(filename):
    """Read and return contents of a file."""
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return f"File '{filename}' not found."

# 6. Lambda Function
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# 7. Loop with Enumerate
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index + 1}. {fruit}")

# 8. Dictionary Comprehension
squares_dict = {x: x ** 2 for x in range(1, 6)}
print(f"Squares: {squares_dict}")

# 9. String Methods
message = "python programming"
print(f"Capitalized: {message.capitalize()}")
print(f"Uppercase: {message.upper()}")

# 10. Conditional Expression
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)
