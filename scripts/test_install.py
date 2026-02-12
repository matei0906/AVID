import torch
import cv2
import numpy as np
import pandas as pd

print("✓ All imports successful!")
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"OpenCV version: {cv2.__version__}")

# Test basic functionality
test_array = np.array([1, 2, 3])
print(f"✓ NumPy working: {test_array}")

# Test if we can create a tensor
test_tensor = torch.tensor([1.0, 2.0, 3.0])
print(f"✓ PyTorch working: {test_tensor}")

print("\n🎉 Everything is set up correctly!")