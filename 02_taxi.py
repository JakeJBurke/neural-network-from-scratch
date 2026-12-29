data = [(1,5), (2,7), (3,9), (4,11)]
weight = 0.5
bias = 0

for step in range(1000):
    for x, target in data:
        guess = x * weight + bias
        error = guess - target
        weight = weight - 0.01 * error * x
        bias = bias - 0.01 * error
        print(step, weight, bias)

cost = 10 * weight + bias
print(cost)