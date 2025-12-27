import torch
from torch import nn
from torch.utils.data import DataLoader
from torch.utils.data import TensorDataset
import pandas as pd
from matplotlib.pylab import plt
import numpy as np

# -------------- Yoink Data ------------------

training_data = pd.read_csv('train.csv') 
testing_data = pd.read_csv('test.csv')

# force all columns to be numeric
training_data = training_data.apply(pd.to_numeric, errors='coerce').fillna(0)
testing_data = testing_data.apply(pd.to_numeric, errors='coerce').fillna(0)

# split features and labels
X_train = torch.tensor(training_data.iloc[:, :-1].values, dtype=torch.float32) # all the columns except tha last one are turned into tensors
y_train = torch.tensor(training_data.iloc[:, -1].values, dtype=torch.float32).unsqueeze(1) # the last column is turned into tensor and reshape it into one long ahh column

# does the same as the training
X_test = torch.tensor(testing_data.iloc[:, :-1].values, dtype=torch.float32)
y_test = torch.tensor(testing_data.iloc[:, -1].values, dtype=torch.float32).unsqueeze(1)


train_dataset = TensorDataset(X_train, y_train) # TensorDataset = input and labels put together into a dataset the dataloader can use
test_dataset = TensorDataset(X_test, y_test) # same for the test dataset

train_dataloader = DataLoader(train_dataset, batch_size=64)
test_dataloader = DataLoader(test_dataset, batch_size=64)

for X, y in test_dataloader:
    print(X.shape, y.shape)
    break

device = torch.accelerator.current_accelerator().type if torch.accelerator.is_available() else "cpu"
print(f"Using {device} device")

# Define model 
class NeuralNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        self.linear_relu_stack = nn.Sequential(
            # running the layers (they go back and forth between the linear(Input784 values and outputs 512) and ReLU(activation))
            nn.Linear(4, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 1)
        )

    # how its moving through the model
    def forward(self, x):
        logits = self.linear_relu_stack(x)
        return logits
    
model = NeuralNetwork().to(device)
print(model)

# setting dictionary for populating it with stuff
training_loss = {}
testing_loss = {}

    
loss_fn = nn.L1Loss() # this calculates the mean absolute error (MAE)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-4) # optimizes parameters and learning rate is at 0.0001 (1 x 10^-3) NOT Hyperparameters (OPERTUNA)

def train(dataloader, model, loss_fn, optimizer, device):
    model.train()
    total_loss = 0.0
    num_batches = len(dataloader)

    for batch, (X, y) in enumerate(dataloader):
        X, y = X.to(device), y.to(device)

        pred = model(X)
        loss = loss_fn(pred, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

        if batch % 100 == 0:
            print(f"training loss: {loss.item():>7f}  [{(batch+1)*len(X):>5d}/{len(dataloader.dataset):>5d}]")

    return total_loss / num_batches




def test(dataloader, model, loss_fn, device): # Tests the model against the test data set
    num_batches = len(dataloader)
    model.eval() # turns off training stuff
    test_loss = 0
    with torch.no_grad(): # turns off gradiant decent and so the ball is no longer rolling in bowl
        for X, y in dataloader:
            X, y = X.to(device), y.to(device)
            pred = model(X) # get the model prediction
            test_loss += loss_fn(pred, y).item()  # calculates how wrong the model is, then converts single number tensor to plain python float (.item())
    test_loss /= num_batches
    print(f"Test Error: \n Avg loss: {test_loss:>8f} \n")
    return test_loss



epochs = 40  # Go through all the batches

for t in range(1, epochs + 1):
    print(f"Epoch {t}\n-------------------------------")
    training_loss[t] = train(train_dataloader, model, loss_fn, optimizer, device)
    testing_loss[t]  = test(test_dataloader, model, loss_fn, device)

print("Done!")

epoch_x = np.arange(1, epochs + 1)

train_y = [training_loss[e] for e in epoch_x]
test_y  = [testing_loss[e]  for e in epoch_x]

plt.plot(epoch_x, train_y, label="Training Loss")
plt.plot(epoch_x, test_y,  label="Testing Loss")

plt.title("Training and Validation Loss")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.xticks(np.arange(1, epochs + 1, 5))  # 1,3,5,...,19
plt.yticks(np.arange(0.1, 0.2, 0.01))
plt.legend(loc="best")
plt.show()

# --------------- Save Model-------------
torch.save(model.state_dict(), 'model_weights.pth')