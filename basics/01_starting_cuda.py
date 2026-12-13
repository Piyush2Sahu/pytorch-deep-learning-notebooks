import torch

if torch.cuda.is_available():
    device = torch.device("cuda")
    print(f"{device} is available")
    print(f"Device name: {torch.cuda.get_device_name(0)}")

else:
    device = torch.device("cpu")
    print(f"Using {device}")

