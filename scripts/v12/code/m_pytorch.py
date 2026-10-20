import torch, torch.nn as nn
torch.manual_seed(0)
device = "cuda" if torch.cuda.is_available() else "cpu"   # same code runs on GPU when present

# Tiny dataset: two interleaved spirals-ish blobs (non-linear boundary), train/val split
n = 600
t = torch.rand(n) * 3.14
cls = torch.randint(0, 2, (n,))
X = torch.stack([torch.cos(t) * (1 + cls) , torch.sin(t) * (1 + cls)], 1) + 0.35 * torch.randn(n, 2)
y = cls.float()
X_tr, y_tr, X_va, y_va = X[:480].to(device), y[:480].to(device), X[480:].to(device), y[480:].to(device)

class MLP(nn.Module):
    def __init__(self, hidden=32, p=0.1):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(2, hidden), nn.ReLU(), nn.Dropout(p), nn.Linear(hidden, hidden), nn.ReLU(), nn.Linear(hidden, 1))
    def forward(self, x):
        return self.net(x).squeeze(-1)           # logits; the loss applies the sigmoid

model = MLP().to(device)
loss_fn = nn.BCEWithLogitsLoss()
opt = torch.optim.AdamW(model.parameters(), lr=1e-2, weight_decay=1e-2)
best, best_state, patience, bad = float("inf"), None, 20, 0
for epoch in range(300):
    model.train()
    for i in range(0, len(X_tr), 64):              # mini-batches
        xb, yb = X_tr[i:i + 64], y_tr[i:i + 64]
        loss = loss_fn(model(xb), yb)
        opt.zero_grad(); loss.backward(); opt.step()  # backprop: autograd fills .grad, optimiser updates
    model.eval()
    with torch.no_grad():
        val = loss_fn(model(X_va), y_va).item()
    if val < best - 1e-4: best, bad, best_state = val, 0, {k: v.clone() for k, v in model.state_dict().items()}
    else: bad += 1
    if bad >= patience:
        print(f"early stop at epoch {epoch}"); break
model.load_state_dict(best_state)
with torch.no_grad():
    acc = ((model(X_va) > 0).float() == y_va).float().mean().item()
print(f"device={device} best val loss={best:.3f} val accuracy={acc:.2f}")

# Autograd in one line: d/dw (w*3)^2 at w=2 is 2*(w*3)*3 = 36
w = torch.tensor(2.0, requires_grad=True); ((w * 3) ** 2).backward(); print("autograd grad:", w.grad.item())
