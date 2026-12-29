data = [(1,15), (2,30), (3,45), (4,60)]
weight = 0.5

for step in range(50):
    for x, target in data:
        guess = x * weight
        error = guess - target
        weight = weight - 0.01 * error * x
    print(step, weight)

pay = weight * 10
print(pay)