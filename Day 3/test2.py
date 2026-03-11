import calculator

result = calculator.add(2, 3)
print("Addition:", result)
result2 = calculator.subtract(5, 2)
print("Subtraction:", result2)

from calculator import add  
result3 = add(10, 5)
print("Addition using import:", result3)

import calculator as calc
result4 = calc.multiply(4, 6)
print("Multiplication using alias:", result4)

