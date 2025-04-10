import torch
from torchvision import models, transforms
from PIL import Image
import urllib

LABELS_URL = "https://raw.githubusercontent.com/pytorch/hub/master/imagenet_classes.txt"
classes = urllib.request.urlopen(LABELS_URL).read().decode('utf-8').split("\n")

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

model = models.resnet18(pretrained=True)
model.eval()

def predict_food(image_input):
    if isinstance(image_input, str):
        image = Image.open(image_input).convert('RGB')
    else:
        image = image_input.convert('RGB')
    
    input_tensor = transform(image).unsqueeze(0)
    with torch.no_grad():
        output = model(input_tensor)
    
    return output  

if __name__ == '__main__':
    test_image = "path/to/your/local/test_image.jpg"
    output = predict_food(test_image)
    print("Model output:", output)
