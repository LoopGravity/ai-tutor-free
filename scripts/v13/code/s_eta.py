# ETA post-processing: routing-engine ETA + a learned residual per (grid cell, hour) bucket, judged by MAE
import random, statistics
random.seed(2)
def trip():
    cell = random.randrange(50); hour = random.randrange(24)
    route_eta = random.uniform(4, 40)                                  # minutes from the road-graph shortest path
    bias = (0.25 if 7 <= hour <= 9 or 16 <= hour <= 18 else 0.02) + (cell % 5) * 0.02   # rush hour and local quirks
    actual = route_eta * (1 + bias) + random.gauss(0, 1.5)
    return cell, hour, route_eta, actual
train = [trip() for _ in range(40_000)]; test = [trip() for _ in range(10_000)]
resid = {}
for cell, hour, eta, act in train: resid.setdefault((cell, hour), []).append((act - eta) / eta)
model = {k: statistics.mean(v) for k, v in resid.items()}
mae_route = statistics.mean(abs(act - eta) for _, _, eta, act in test)
mae_post = statistics.mean(abs(act - eta * (1 + model.get((c, h), 0))) for c, h, eta, act in test)
print(f"MAE routing engine only: {mae_route:.2f} min   with residual model: {mae_post:.2f} min")
print("serving: one dictionary lookup per request; latency budget is single-digit milliseconds")
