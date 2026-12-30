data = [(1, 2, 6), (2, 1, 7.5), (3, 4, 11), (4, 2, 12), (2, 6, 10)]
weight1 = 0.5
weight2 = 0.5
bias = 0

def neuron(x1, x2):
    return x1 * weight1 + x2 * weight2 + bias

for step in range(3000):
    for x1, x2, target in data:
        guess = x1 * weight1 + x2 * weight2 + bias
        error = guess - target
        weight1 = weight1 - 0.01 * error * x1
        weight2 = weight2 - 0.01 * error * x2
        bias = bias - 0.01 * error
    print(step, weight1, weight2, bias)

miles = float(input("Ride Distance? "))
minutes = float(input("Ride Period? "))
print("Total", neuron(miles, minutes))
   