import tracemalloc, torch, torch.nn as nn
from torch.utils.tensorboard import SummaryWriter

tracemalloc.start()
torch.manual_seed(0)
X_train, y_train = torch.randn(40, 20), torch.randn(40, 1)
X_val, y_val = torch.randn(200, 20), torch.randn(200, 1)
snapshot = tracemalloc.take_snapshot()
print("Biggest memory use while loading data:")
for stat in snapshot.statistics("lineno")[:3]:
    print("  ", stat)

model = nn.Sequential(nn.Linear(20, 256), nn.ReLU(), nn.Linear(256, 1))
opt = torch.optim.Adam(model.parameters(), lr=0.01)
writer = SummaryWriter("runs/overfit-demo")
for step in range(300):
    loss = nn.functional.mse_loss(model(X_train), y_train)
    opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad():
        val = nn.functional.mse_loss(model(X_val), y_val)
    writer.add_scalar("loss/train", loss.item(), step)
    writer.add_scalar("loss/val", val.item(), step)
writer.close()
print(f"final train loss {loss.item():.4f} | final val loss {val.item():.4f}")
