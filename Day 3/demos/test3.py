from shapes import circle
circle_area = circle.get_circle(5)
print(f"The area of the circle is: {circle_area}")
from shapes import rectangle
rectangle_area = rectangle.get_rectangle(4, 6)
print(f"The area of the rectangle is: {rectangle_area}")

import shapes.circle
from shapes import rectangle

circle_area = shapes.circle.get_circle(5)