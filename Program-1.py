class Calculator:
    def __init__(self, numbers, operation):
        self.numbers = numbers
        self.operation = operation.lower()

    def calculate(self):
        if not self.numbers:
            return "No numbers to calculate"
        
        result = self.numbers[0]
        i = 1
        while i < len(self.numbers):
            if self.operation == "add":
                result += self.numbers[i]
            elif self.operation == "subtract":
                result -= self.numbers[i]
            elif self.operation == "multiply":
                result *= self.numbers[i]
            elif self.operation == "divide":
                if self.numbers[i] != 0:
                    result /= self.numbers[i]
                else:
                    return "Error: Division by zero"
            else:
                return "Invalid operation"
            i += 1
        return result

# User chooses how many numbers
count = int(input("How many numbers do you want to calculate? "))
numbers = []
for i in range(count):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

operation = input("Enter operation (add, subtract, multiply, divide): ")

calc = Calculator(numbers, operation)
print("Result:", calc.calculate())
