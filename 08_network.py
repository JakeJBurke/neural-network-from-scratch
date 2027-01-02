layer_weights = [[1], [-1]]
layer_biases = [0, 0]
output_weights = [1, 1]
output_bias = 0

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

print(network([5]))
print(network([-5]))
print(network([-12]))
