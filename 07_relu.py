layer_weights = [[1], [-1]]
layer_biases = [0, 0]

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

print(layer([5]))
print(layer([-5]))
