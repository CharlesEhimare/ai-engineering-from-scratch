import sys, time, torch
import torch.nn as nn

BREAK_NAN = "--nan" in sys.argv          # run with --nan to plant a bug

def load_batch():
    time.sleep(0.02)                     # pretend slow disk reading
    return torch.randn(64, 20), torch.randn(64, 1)

model = nn.Sequential(nn.Linear(20, 32), nn.ReLU(), nn.Linear(32, 1))
opt = torch.optim.SGD(model.parameters(), lr=0.01)

for step in range(50):
    x, y = load_batch()
    out = model(x)
    if BREAK_NAN and step == 30:
        out = out / 0 * 0                # bug: 0/0 = NaN
    loss = nn.functional.mse_loss(out, y)
    if torch.isnan(loss):
        print(f"NaN loss at step {step}! Stopping.")
        breakpoint()                     # pause here and look around
        break
    opt.zero_grad(); loss.backward(); opt.step()
    if step % 10 == 0:
        print(f"step {step} loss {loss.item():.4f}")
print("done")
