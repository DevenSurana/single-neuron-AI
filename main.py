import numpy as np

"""
y = (w1 * hours) + b
y = final score
w1 = average points gained per hours studied

hours = number of hours studied (input of the prompt)

b = bias (baseline score) <- idk how to determine this

breaking down the equation
final score = (average pts per hour * hours studied) + baseline
                        ^                   ^
            this is what most ppl get so times it by hours studied

AI said this
y = X * w1 + b
y = mx +b apparenetly

w1 is slope
x is input so hours studied
final score = hours studied (input) * pts gained per hour studied + baseline
 
"""

#w and b is calculated over time

#y = wx + b
y = 0
w = 0
x = 0
b = 0
g = 0 # guess
e = 3.0 # error
iter = 0
learning_rate = 0.01

X = np.array([
    #hours studied, score
    [2.0, 98.0], # test 1
    [5.0, 92.0], # test 2
    [3.5, 96.5] # etc.
])

es = []
ws = []
for _ in range(10000):
    es = []
    e = 0
    print(b)
    for i in X:
        x = i[0]
        y = i[1]
        g = w*x+b
        print("G:", g)
        print("Actual:", y)
        if y == g:
            continue
        else:
            # measure the error
            es.append(float(g - y))
            ws.append(float(g - y)*x)
            # nudge

    e = sum(es)/len(es)
    print("E:", e)
    b += -e
    w = w - (learning_rate*(sum(ws)/len(ws)))
    print("w:", w)
    iter += 1

print(iter)
print(b)
print(w)

w = float(w)
b = float(b)
hours_studied = int(input("for how many hours did you study "))
prediction = w*hours_studied+b
prediction = 100 if prediction > 100 else prediction
prediction = round(prediction, 2)
print("You'll prolly get a", prediction, "on your next test")