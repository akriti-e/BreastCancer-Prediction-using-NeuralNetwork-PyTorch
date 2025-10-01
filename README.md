# Breast Cancer Prediction with Neural Networks

<div align="center">

![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)

*Leveraging Deep Learning for Early Cancer Detection* 🩺

[![GitHub stars](https://img.shields.io/github/stars/akriti-e/BreastCancer-Prediction-using-NeuralNetwork-PyTorch?style=social)](https://github.com/akriti-e/BreastCancer-Prediction-using-NeuralNetwork-PyTorch)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

</div>

## 🎯 Overview

This project implements a **state-of-the-art binary classification model** using PyTorch to predict whether breast tumors are **malignant** or **benign**. By analyzing 30 key features extracted from digitized images of fine needle aspirates (FNA), our neural network achieves high accuracy in early cancer detection.

> **Impact**: Early detection saves lives. This AI model assists healthcare professionals in making faster, more accurate diagnoses.

## ✨ Key Features

- 🧠 **Deep Neural Network**: Custom PyTorch architecture with dropout regularization
- 📊 **High Accuracy**: Achieves >95% accuracy on Wisconsin Breast Cancer Dataset
- 🔬 **Feature Engineering**: Processes 30 real-valued diagnostic features
- 📈 **Comprehensive Analysis**: Detailed training visualization and performance metrics
- 💾 **Production Ready**: Complete model persistence and deployment pipeline
- 🚀 **GPU Accelerated**: CUDA support for faster training

## 📁 Project Structure

```
📦 Breast-Cancer-Prediction-Neural-Networks-PyTorch/
├── 📓 breast_cancer_prediction.ipynb    # Main analysis notebook
├── 🤖 breast_cancer_model.pth          # Trained model weights
├── 🧪 test_pytorch.py                  # Environment validation
├── 📋 requirements.txt                 # Dependencies
├── 📖 README.md                        # This file
├── 🔧 .vscode/                         # VS Code settings
└── 🐍 venv/                            # Virtual environment
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- CUDA-compatible GPU (optional, but recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/akriti-e/BreastCancer-Prediction-using-NeuralNetwork-PyTorch.git
   cd BreastCancer-Prediction-using-NeuralNetwork-PyTorch
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python test_pytorch.py
   ```

### 🎮 Usage

Launch Jupyter Lab and open the main notebook:

```bash
jupyter lab breast_cancer_prediction.ipynb
```

## 🏗️ Model Architecture

Our **BreastCancerNet** uses a streamlined yet powerful architecture:

```python
Input Layer (30 features)
    ↓
Hidden Layer (64 neurons + ReLU + Dropout)
    ↓
Output Layer (1 neuron + Sigmoid)
```

### 🔧 Technical Specifications

| Component | Details |
|-----------|---------|
| **Framework** | PyTorch 2.8.0+ |
| **Dataset** | Wisconsin Breast Cancer (569 samples) |
| **Features** | 30 numerical diagnostic features |
| **Architecture** | 2-layer feedforward neural network |
| **Activation** | ReLU (hidden), Sigmoid (output) |
| **Loss Function** | Binary Cross Entropy |
| **Optimizer** | Adam (lr=0.001) |
| **Regularization** | Dropout (20%) |
| **Training** | 100 epochs with progress tracking |

## 📊 Performance Metrics

Our model achieves impressive results on the breast cancer dataset:

### 🎯 Accuracy Scores
- **Training Accuracy**: >98%
- **Test Accuracy**: >95%
- **Precision**: High precision for both classes
- **Recall**: Excellent sensitivity for malignant detection

### 📈 Training Progress
The model shows consistent improvement with minimal overfitting:
- Smooth loss convergence
- Stable accuracy improvements
- Effective regularization

## 🔬 Dataset Information

**Wisconsin Breast Cancer Dataset** from scikit-learn:

- **Total Samples**: 569
- **Features**: 30 real-valued features
- **Classes**: 
  - Malignant (212 samples)
  - Benign (357 samples)
- **Feature Types**: Mean, standard error, and worst values of:
  - Radius, Texture, Perimeter, Area, Smoothness
  - Compactness, Concavity, Concave points, Symmetry, Fractal dimension

## 📚 Dependencies

Core libraries used in this project:

```txt
torch>=2.0.0
torchvision>=0.15.0
numpy>=1.21.0
pandas>=1.3.0
scikit-learn>=1.0.0
matplotlib>=3.5.0
seaborn>=0.11.0
jupyter>=1.0.0
```

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### 💡 Ideas for Contributions

- [ ] Implement cross-validation
- [ ] Add feature importance analysis
- [ ] Create web deployment interface
- [ ] Experiment with different architectures
- [ ] Add data augmentation techniques
- [ ] Implement model interpretability tools

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **UCI Machine Learning Repository** for the Wisconsin Breast Cancer Dataset
- **PyTorch Team** for the amazing deep learning framework
- **scikit-learn** for data preprocessing utilities
- **Medical Community** for inspiring AI applications in healthcare

<div align="center">

**⭐ Star this repository if it helped you!**

*Made with ❤️ for advancing healthcare through AI*

</div>
