data = [(1,5), (2,7), (3,9), (4,11)]
weight = 0.5
bias = 0

def neuron(x):
    return x * weight + bias

for step in range(1000):
    for x, target in data:
        guess = x * weight + bias
        error = guess - target
        weight = weight - 0.01 * error * x
        bias = bias - 0.01 * error
    print(step, weight, bias)

miles = float(input("Ride Distance? "))
print("Total", neuron(miles))
