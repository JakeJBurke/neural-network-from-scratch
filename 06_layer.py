inputs = [10, 8, 2]
layer_weights = [[2, 0.5, 1], [1.5, 1, 0], [3, 0, 0.5]]
layer_biases = [3, 5, 0]

def neuron(inputs, weights, bias):
    total = 0
    for i in range(len(inputs)):
        total = total + inputs[i] * weights[i]
    return total + bias

def layer(inputs):
    outputs = []
    for i in range(len(layer_weights)):
        outputs.append(neuron(inputs, layer_weights[i], layer_biases[i]))
    return(outputs)

print(layer(inputs))

