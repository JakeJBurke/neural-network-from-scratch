inputs = [10, 8, 2]
weights = [2, 0.5, 1]
bias = 3

def neuron(inputs):
    total = 0
    for i in range(len(inputs)):
        total = total + inputs[i] * weights[i]
    return total + bias

print(neuron(inputs))