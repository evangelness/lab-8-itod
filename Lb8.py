A = [1, 2, 3, 4, 5]
for element in A:
    print(element)


x = 11
y = 1
while y < x:
    print(y)
    y = y + 1


for i in range(-5, 6):
    print(i)


squares = ['red', 'yellow', 'green', 'purple', 'blue']
for color in squares:
    print(color)


squares = ['orange', 'orange', 'purple', 'blue', 'orange']
new_squares = []
i = 0

while i < len(squares) and squares[i] == 'orange':
    new_squares.append(squares[i])
    i += 1

print(new_squares)


def f(a, b):
    return a * b


a = 4
b = 2
if a * b == f(a, b):
    print("correct")
else:
    print("incorrect")


class Car(object):
    def __init__(self, make, model, color):
        self.make = make
        self.model = model
        self.color = color
        self.owner_number = 0

    def car_info(self):
        print("make:", self.make)
        print("model:", self.model)
        print("color:", self.color)
        print("number of owners:", self.owner_number)

    def sell(self):
        self.owner_number = self.owner_number + 1

my_car = Car(make="BMW", model="M3", color="red")

print(" Інформація про авто:")
my_car.car_info()

for i in range(5):
    my_car.sell()

print("Інформація після 5 продажів:")
my_car.car_info()
