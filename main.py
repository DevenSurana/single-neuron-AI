import numpy
import numpy as np
from helpers import train, dump_json, load_json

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
hours_studied = 0

# lets get some input for the scores
tmp_list = []
exams = int(input("How many exams did you have this year? "))
for i in range(exams):
    while True:
        try:
            hours = float(input("How long did you study for exam "+str(i+1)+"? (In hours): "))
            score = float(input("What score did you get? "))
            if score > 100:
                print("Your score cannot be greater than 100.")
                continue

            break
        except Exception as excpetion:
            if excpetion is KeyboardInterrupt:
                quit()
            print("Please enter a valid number")
            continue

    tmp_list.append([hours, score])

X = np.array(tmp_list)
print(X)


"""X = np.array([
    [2.0, 89.0],
    [5.0, 98.0],
    [3.5, 96.5]
])"""
old_X = np.array([])

w, b, old_X = load_json("weights.json")
# fun stuff
if not numpy.array_equal(old_X, X):
    print("TRAINING...")
    w, b = train(10000, X, learning_rate)
else:
    print("Model has already been trained\n")

while True:
    try:
        hours_studied = int(input("for how many hours did you study "))
        break
    except Exception as excpetion:
        if excpetion is KeyboardInterrupt:
            quit()
        print("Give a integer")
        continue

prediction = round(w*hours_studied+b, 2)
prediction = 100 if prediction > 100 else prediction # cap grade at 100 bc that's how % works

print("You'll prolly get a", prediction, "on your next test")

dump_json("weights.json", X, w, b)