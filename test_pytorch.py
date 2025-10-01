#!/usr/bin/env python3
"""
Test script to verify PyTorch installation
"""

import torch
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def test_pytorch():
    print("=== PyTorch Installation Test ===")
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    
    # Create a simple tensor
    x = torch.tensor([1.0, 2.0, 3.0])
    print(f"Test tensor: {x}")
    
    # Test basic operations
    y = x * 2
    print(f"Tensor multiplication: {y}")
    
    print("✅ PyTorch is working correctly!")
    
    print("\n=== Other Packages Test ===")
    print(f"Pandas version: {pd.__version__}")
    print(f"NumPy version: {np.__version__}")
    print("✅ All packages installed successfully!")

if __name__ == "__main__":
    test_pytorch()