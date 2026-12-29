data = [(1, 2), (2, 4), (3, 6)]
weight = 0.5

for step in range(50):
    for x, target in data:
        guess = x * weight
        error = guess - target
        weight = weight - 0.01 * error * x
    print(step, weight)

test_x = 10
test_target = 20
test_guess = test_x * weight

print("guess:", test_guess)
print("off by:", test_guess - test_target)