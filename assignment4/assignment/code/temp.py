import torch
import torch.nn as nn
import torch.optim as optim

model = nn.Sequential(
    nn.Conv2d(in_channels=1, out_channels=8, kernel_size=3, padding=1), 
    nn.ReLU(),
    nn.Conv2d(in_channels=8, out_channels=1, kernel_size=1), 
    nn.Sigmoid()
)

def train_fast(train_loader, epochs=5):
    optimizer = optim.Adam(model.parameters(), lr=0.01)
    criterion = nn.BCELoss() 
    
    model.train()
    for epoch in range(epochs):
        for images, target_heatmaps in train_loader:
            optimizer.zero_grad()
            predictions = model(images)
            loss = criterion(predictions, target_heatmaps)
            loss.backward()
            optimizer.step()
            
    return model