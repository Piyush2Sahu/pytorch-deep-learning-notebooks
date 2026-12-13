# PyTorch Learning Journey

A hands-on collection of Jupyter notebooks for learning deep learning with
PyTorch. This repository progresses from CUDA setup and basic artificial neural
networks to convolutional networks, transfer learning, hyperparameter tuning,
and a recurrent neural network.
Additional sequence models, including LSTMs and encoder-decoder architectures,
are planned for upcoming notebook additions.

The projects use practical datasets and explain the core PyTorch workflow:
preparing data, building model architectures, selecting loss functions and
optimizers, training models, evaluating predictions, and tuning performance.

## Topics Covered

- PyTorch and CUDA environment setup
- Tensors and the `torch.nn` module
- Custom datasets and `DataLoader`
- Artificial neural networks
- Training and optimization
- Hyperparameter tuning with Optuna
- Convolutional neural networks (CNNs)
- Tuning CNN architectures
- Transfer learning with pretrained VGG16
- Recurrent neural networks (RNNs)
- LSTM networks *(planned)*
- Encoder-decoder architectures *(planned)*
- Text tokenization and vocabulary building

## Repository Structure

| File or folder | Description |
|---|---|
| `basics/01_starting_cuda.py` | Checks that PyTorch can access a CUDA-enabled GPU. |
| `basics/02_creating_simple_ANN.ipynb` | Builds a basic artificial neural network. |
| `basics/03_working_with_NN_module.ipynb` | Demonstrates reusable model components from `torch.nn`. |
| `basics/04_working_with_dataset_class.ipynb` | Introduces custom PyTorch datasets and data loading. |
| `basics/05_creating_ANN.ipynb` | Creates a complete feed-forward neural network. |
| `basics/06_optimize_NN.ipynb` | Explores neural-network training and optimization. |
| `basics/07_optuna_1.ipynb` to `07_optuna_3.ipynb` | Uses Optuna for hyperparameter optimization experiments. |
| `basics/08_cnn.ipynb` | Builds a convolutional neural network for image classification. |
| `basics/09_cnn_tuned.ipynb` | Tunes CNN parameters to improve model performance. |
| `basics/10_transfer_learning.ipynb` | Applies pretrained VGG16 weights with transfer learning. |
| `basics/11_RNN/11_RNN.ipynb` | Implements an RNN with tokenized question-and-answer text. |
| `basics/11_RNN/100_Unique_QA_Dataset.csv` | Small question-and-answer dataset used by the RNN notebook. |

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd pytorch
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install the required packages

```bash
python -m pip install --upgrade pip
python -m pip install jupyter torch torchvision pandas numpy matplotlib scikit-learn optuna
```

For GPU acceleration, install a PyTorch build that matches your CUDA setup.
Otherwise, the notebooks can run on CPU.

### 4. Launch Jupyter

```bash
jupyter notebook
```

Open notebooks in the `basics` folder and run the cells in order.

## Requirements

- Python 3
- PyTorch
- torchvision
- Jupyter Notebook
- pandas
- NumPy
- Matplotlib
- scikit-learn
- Optuna

Internet access may be required for notebooks that download datasets or
pretrained model weights.

## Suggested Learning Path

1. Check the environment with `01_starting_cuda.py`.
2. Learn the PyTorch basics from notebooks `02` through `06`.
3. Experiment with hyperparameters in the three Optuna notebooks.
4. Move to image models with the CNN and tuned-CNN notebooks.
5. Explore transfer learning with VGG16.
6. Finish with the RNN question-and-answer example.

## Upcoming Topics

- Long Short-Term Memory (LSTM) networks
- Encoder-decoder sequence models
- Sequence-to-sequence text generation or translation experiments

## Notes

- Several notebooks use Fashion-MNIST or Fashion-MNIST through OpenML.
- The RNN notebook currently contains a Windows-specific absolute dataset path;
  update it to the local path of `100_Unique_QA_Dataset.csv` when running
  outside the original environment.
- PyTorch output and training time can vary depending on hardware, package
  versions, and random initialization.
