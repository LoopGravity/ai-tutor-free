import math, torch, torch.nn as nn, torch.nn.functional as F
torch.manual_seed(0)
text = "to be or not to be that is the question " * 20
chars = sorted(set(text)); stoi = {c: i for i, c in enumerate(chars)}
data = torch.tensor([stoi[c] for c in text])
V, T, D, H = len(chars), 16, 32, 4                 # vocab, context, model width, heads

class CausalSelfAttention(nn.Module):
    def __init__(self):
        super().__init__()
        self.qkv, self.proj = nn.Linear(D, 3 * D), nn.Linear(D, D)
        self.register_buffer("mask", torch.tril(torch.ones(T, T)).bool())
    def forward(self, x):
        B, t, _ = x.shape
        q, k, v = self.qkv(x).split(D, dim=2)
        q, k, v = [z.view(B, t, H, D // H).transpose(1, 2) for z in (q, k, v)]   # (B, H, t, d_head)
        att = (q @ k.transpose(-2, -1)) / math.sqrt(D // H)                       # scaled dot product
        att = att.masked_fill(~self.mask[:t, :t], float("-inf")).softmax(-1)      # no peeking at the future
        return self.proj((att @ v).transpose(1, 2).reshape(B, t, D))

class TinyGPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.tok, self.pos = nn.Embedding(V, D), nn.Embedding(T, D)               # learned positions
        self.ln1, self.attn, self.ln2 = nn.LayerNorm(D), CausalSelfAttention(), nn.LayerNorm(D)
        self.mlp, self.head = nn.Sequential(nn.Linear(D, 4 * D), nn.GELU(), nn.Linear(4 * D, D)), nn.Linear(D, V)
    def forward(self, idx):
        x = self.tok(idx) + self.pos(torch.arange(idx.shape[1]))
        x = x + self.attn(self.ln1(x))                                             # residual + pre-norm
        x = x + self.mlp(self.ln2(x))
        return self.head(x)

model = TinyGPT(); opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
for step in range(301):                            # "pre-training": next-character prediction
    ix = torch.randint(0, len(data) - T - 1, (32,))
    xb = torch.stack([data[i:i + T] for i in ix]); yb = torch.stack([data[i + 1:i + T + 1] for i in ix])
    loss = F.cross_entropy(model(xb).view(-1, V), yb.view(-1))
    opt.zero_grad(); loss.backward(); opt.step()
    if step % 100 == 0: print(f"step {step} loss {loss.item():.3f}  (uniform guess = {math.log(V):.3f})")

idx = torch.tensor([[stoi["t"]]])
for _ in range(40):
    probs = model(idx[:, -T:])[:, -1].softmax(-1)
    idx = torch.cat([idx, torch.multinomial(probs, 1)], 1)
print("sample:", "".join(chars[i] for i in idx[0].tolist()))
