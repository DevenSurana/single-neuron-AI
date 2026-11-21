import json
import numpy as np

def train(iters, data, learning_rate):
    es = []
    ws = []

    w = 0
    b = 0
    X = data
    for _ in range(iters):
        es = []
        e = 0
        for i in X:
            x = i[0]
            y = i[1]
            g = w * x + b
            # measure the error
            es.append(float(g - y))
            ws.append(float(g - y) * x)

        e = sum(es) / len(es)
        b += -e
        w = w - (learning_rate * (sum(ws) / len(ws)))

    return float(w), float(b)

def dump_json(file, data, w, b):
    payload = {
        "linear": {
            "w": float(w),
            "b": float(b)
        },
        "matrix": data.tolist()
    }
    with open(file, "w") as f:
        json.dump(payload, f, indent=2)
        return 0


def load_json(file):
    with open(file, "r") as f:
        loaded = json.load(f)

    w = float(loaded["linear"]["w"])
    b = float(loaded["linear"]["b"])
    matrix = np.array(loaded["matrix"])

    return w, b, matrix
