from decimal import Decimal

x = Decimal("0.0")
increment = Decimal("0.1")

while 99000 * ((x + 1) / 100) != 121000 * (x / 100):
    x += increment
print(f"This is the solution: {x}")
