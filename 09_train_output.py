layer_weights = [[1], [-1]]
layer_biases = [0, 0]
output_weights = [0.5, 0.2]
output_bias = 0
data = [(-3, 3), (-2, 2), (-1, 1), (1, 1), (2, 2), (3, 3)]

def relu(number):
    if number > 0:
        return number
    else:
        return 0
    
def neuron(inputs, weights, bias):
    total = 0
    for i in range(len(inputs)):
        total = total + inputs[i] * weights[i]
    return total + bias

def layer(inputs):
    outputs = []
    for i in range(len(layer_weights)):
        outputs.append(relu(neuron(inputs, layer_weights[i], layer_biases[i])))
    return(outputs)

def network(inputs):
    hidden = layer(inputs)
    return neuron(hidden, output_weights, output_bias)

for step in range(1000):
    for x, target in data:
        hidden = layer([x])
        guess = neuron(hidden, output_weights, output_bias)
        error = guess - target
        for i in range(len(output_weights)):
            output_weights[i] = output_weights[i] - 0.01 * error * hidden[i]
        output_bias = output_bias - 0.01 * error

print(output_weights, output_bias)
print(network([5]))
print(network([-5]))
print(network([-12]))