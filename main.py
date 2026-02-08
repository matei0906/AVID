# Startring architechture for AI video detection using PyTorch. This model combines a pretrained ResNet for spatial feature 
# extraction and an LSTM for temporal analysis, followed by a classifier to distinguish between real and AI-generated videos.
import torch
import torch.nn as nn
from torchvision import models

class VideoDetector(nn.Module):
    def __init__(self):
        super().__init__()
        # Use pretrained ResNet for feature extraction
        self.cnn = models.resnet50(pretrained=True)
        self.cnn.fc = nn.Linear(2048, 512)
        
        # LSTM to analyze temporal patterns
        self.lstm = nn.LSTM(512, 256, batch_first=True)
        
        # Classifier
        self.fc = nn.Sequential(
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(128, 2)  # real vs AI
        )
    
    def forward(self, x):
        # x shape: (batch, frames, channels, height, width)
        batch_size, frames, c, h, w = x.size()
        
        # Process each frame
        features = []
        for i in range(frames):
            feat = self.cnn(x[:, i])
            features.append(feat)
        
        features = torch.stack(features, dim=1)
        
        # Temporal analysis
        lstm_out, _ = self.lstm(features)
        
        # Use last output
        output = self.fc(lstm_out[:, -1])
        return output