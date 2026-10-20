import numpy as np

# 1) Linear algebra: embeddings are vectors, similarity is a (normalised) dot product
cat, kitten, invoice = np.array([0.9, 0.8, 0.1]), np.array([0.85, 0.75, 0.2]), np.array([0.1, 0.2, 0.95])
cos = lambda a, b: a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
print(f"cos(cat, kitten)={cos(cat, kitten):.3f}  cos(cat, invoice)={cos(cat, invoice):.3f}")

# 2) Calculus: chain rule for loss = (w*x + b - y)^2, checked numerically
x, y, w, b = 2.0, 7.0, 1.5, 0.5
loss = lambda w, b: (w * x + b - y) ** 2
err = w * x + b - y                       # inner function
dw, db = 2 * err * x, 2 * err * 1         # outer derivative * inner derivative
h = 1e-6
print("analytic", (dw, db), "numeric", (round((loss(w + h, b) - loss(w - h, b)) / (2 * h), 4),
                                         round((loss(w, b + h) - loss(w, b - h)) / (2 * h), 4)))

# 3) Optimisation: gradient descent vs Adam on noisy linear data (true w=3, b=1)
rng = np.random.default_rng(0)
X = rng.uniform(-1, 1, 200); Y = 3 * X + 1 + rng.normal(0, 0.1, 200)
def grads(p):
    e = p[0] * X + p[1] - Y
    return np.array([2 * (e * X).mean(), 2 * e.mean()]), (e ** 2).mean()

for lr in (0.01, 0.5, 1.2):               # too small, good, too large
    p = np.zeros(2)
    for _ in range(50):
        g, mse = grads(p); p -= lr * g
    print(f"GD lr={lr:<4} -> w={p[0]:.3g} b={p[1]:.3g} mse={mse:.3g}")

p, m, v = np.zeros(2), np.zeros(2), np.zeros(2)
b1, b2, eps, lr = 0.9, 0.999, 1e-8, 0.1   # Adam defaults except lr
for t in range(1, 201):
    g, mse = grads(p)
    m = b1 * m + (1 - b1) * g; v = b2 * v + (1 - b2) * g ** 2
    mh, vh = m / (1 - b1 ** t), v / (1 - b2 ** t)
    p -= lr * mh / (np.sqrt(vh) + eps)
print(f"Adam      -> w={p[0]:.3f} b={p[1]:.3f} mse={mse:.4f}")
