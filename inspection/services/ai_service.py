import torch
import numpy as np
from PIL import Image
import torchvision.models as models
import torchvision.transforms as transforms

_model = None
_device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def get_model():
    global _model
    if _model is None:
        model = models.mobilenet_v2(pretrained=True)
        model.classifier = torch.nn.Identity()  # remove classification head
        model = model.to(_device)
        model.eval()
        _model = model
    return _model


def preprocess_image(image_path):
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

    img = Image.open(image_path).convert("RGB")
    img_tensor = transform(img).unsqueeze(0)  # add batch dimension
    return img_tensor.to(_device)


def generate_embedding(image_path):
    model = get_model()
    processed = preprocess_image(image_path)

    with torch.no_grad():
        embedding = model(processed)

    return embedding.cpu().numpy().flatten().tolist()