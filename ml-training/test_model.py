"""
Quick test script to verify the trained PyTorch model works correctly.
"""

import os
import json
import numpy as np
from PIL import Image
import torch
import torch.nn as nn
from torchvision import transforms, models
from torchvision.models import ResNet50_Weights

class FishModel(nn.Module):
    """Model architecture matching training."""
    def __init__(self, num_classes):
        super(FishModel, self).__init__()
        self.base = models.resnet50(weights=None)
        num_features = self.base.fc.in_features
        self.base.fc = nn.Sequential(
            nn.Dropout(0.5),
            nn.Linear(num_features, 512),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Linear(256, num_classes)
        )
    
    def forward(self, x):
        return self.base(x)

def load_test_image(image_path, img_size=(224, 224)):
    """Load and preprocess a test image."""
    transform = transforms.Compose([
        transforms.Resize(img_size),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
    
    img = Image.open(image_path).convert('RGB')
    img_tensor = transform(img).unsqueeze(0)  # Add batch dimension
    return img_tensor

def predict_fish_species(model_path, image_path, model_info_path='models/model_info.json', device=None):
    """
    Predict fish species from an image.
    
    Args:
        model_path: Path to the trained .pth model file
        image_path: Path to the image to classify
        model_info_path: Path to model info JSON file
        device: Device to use ('cuda', 'cpu', or None for auto-detect)
    
    Returns:
        Dictionary with predictions
    """
    # Detect device
    if device is None:
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    else:
        device = torch.device(device)
    
    print(f"Using device: {device}")
    
    # Load model info
    if os.path.exists(model_info_path):
        with open(model_info_path, 'r') as f:
            model_info = json.load(f)
        classes = model_info['classes']
        num_classes = model_info['num_classes']
        img_size = tuple(model_info.get('img_size', [224, 224]))
    else:
        print(f"Warning: Model info not found at {model_info_path}")
        print("Trying to infer from data directory...")
        # Try to infer classes from data directory
        test_dir = 'data/processed/test'
        if os.path.exists(test_dir):
            classes = sorted([d for d in os.listdir(test_dir) 
                            if os.path.isdir(os.path.join(test_dir, d))])
            num_classes = len(classes)
            img_size = (224, 224)
        else:
            raise ValueError("Cannot determine model classes. Please ensure model_info.json exists or data directory is available.")
    
    # Load model
    print(f"Loading model from {model_path}...")
    model = FishModel(num_classes)
    model.load_state_dict(torch.load(model_path, map_location=device))
    model = model.to(device)
    model.eval()
    
    # Load and preprocess image
    print(f"Processing image {image_path}...")
    img_tensor = load_test_image(image_path, img_size)
    img_tensor = img_tensor.to(device)
    
    # Make prediction
    with torch.no_grad():
        outputs = model(img_tensor)
        probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
        top_probs, top_indices = torch.topk(probabilities, min(5, num_classes))
    
    # Display results
    print("\n" + "=" * 50)
    print("Fish Species Prediction Results")
    print("=" * 50)
    
    results = []
    for idx, prob in zip(top_indices.cpu().numpy(), top_probs.cpu().numpy()):
        species = classes[idx] if idx < len(classes) else f"Class_{idx}"
        results.append({
            'species': species,
            'confidence': float(prob)
        })
        print(f"{species}: {prob*100:.2f}%")
    
    print("=" * 50)
    
    return results

def main():
    """Main test function."""
    print("Testing fish detection model (PyTorch)...\n")
    
    # Check if model exists
    model_path = 'models/best_model.pth'
    if not os.path.exists(model_path):
        # Try old TensorFlow model
        if os.path.exists('models/best_model.h5'):
            print(f"Error: Found old TensorFlow model (.h5), but need PyTorch model (.pth)")
            print("Please train the model first with PyTorch by running: python train.py")
        else:
            print(f"Error: Model not found at {model_path}")
            print("Please train the model first by running: python train.py")
        return
    
    # Example usage
    print("To test with an image, use:")
    print("  python test_model.py <path_to_image>")
    print("\nExample:")
    print("  python test_model.py data/processed/test/grouper/sample.jpg")
    
    # If image path provided as argument, test it
    import sys
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        if os.path.exists(image_path):
            predict_fish_species(model_path, image_path)
        else:
            print(f"Error: Image not found at {image_path}")
    else:
        # Test with a random image from test set if available
        test_dir = 'data/processed/test'
        if os.path.exists(test_dir):
            # Find any test image
            for root, dirs, files in os.walk(test_dir):
                for file in files:
                    if file.lower().endswith(('.jpg', '.jpeg', '.png')):
                        image_path = os.path.join(root, file)
                        print(f"\nTesting with: {image_path}")
                        predict_fish_species(model_path, image_path)
                        return
            
            print("No test images found in data/processed/test/")
        else:
            print("No test data available. Add test images to data/processed/test/")

if __name__ == "__main__":
    main()
