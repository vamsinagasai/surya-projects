"""A small convolutional network. Small enough to run in plain JavaScript on a phone."""
import torch.nn as nn


def build():
    return nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # 32 -> 16
        nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # 16 -> 8
        nn.Conv2d(32, 48, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # 8 -> 4
        nn.Flatten(), nn.Dropout(0.3), nn.Linear(48 * 4 * 4, 10),
    )
