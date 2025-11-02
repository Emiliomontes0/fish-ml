"""
Quick test script to verify the trained model works correctly.
"""

import os
import numpy as np
from PIL import Image
from tensorflow import keras
import json

def load_test_image(image_path):
    """Load and preprocess a test image."""
    img = Image.open(image_path).convert('RGB')
    img = img.resize((224, 224), Image.Resampling.LANCZOS)
    img_array = np.array(img) / 255.0
    return np.expand_dims(img_array, axis=0)

def predict_fish_species(model_path, image_path, model_info_path='models/model_info.json'):
    """
    Predict fish species from an image.
    
    Args:
        model_path: Path to the trained .h5 model file
        image_path: Path to the image to classify
        model_info_path: Path to model info JSON file
    
    Returns:
        Dictionary with predictions
    """
    # Load model
    print(f"Loading model from {model_path}...")
    model = keras.models.load_model(model_path)
    
    # Load model info
    if os.path.exists(model_info_path):
        with open(model_info_path, 'r') as f:
            model_info = json.load(f)
        classes = model_info['classes']
    else:
        print(f"Warning: Model info not found at {model_info_path}")
        classes = []
    
    # Load and preprocess image
    print(f"Processing image {image_path}...")
    img_array = load_test_image(image_path)
    
    # Make prediction
    predictions = model.predict(img_array, verbose=0)
    top_indices = np.argsort(predictions[0])[-5:][::-1]
    
    # Display results
    print("\n" + "=" * 50)
    print("Fish Species Prediction Results")
    print("=" * 50)
    
    results = []
    for idx in top_indices:
        prob = predictions[0][idx]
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
    print("Testing fish detection model...\n")
    
    # Check if model exists
    model_path = 'models/best_model.h5'
    if not os.path.exists(model_path):
        print(f"Error: Model not found at {model_path}")
        print("Please train the model first by running: python train.py")
        return
    
    # Example usage
    print("To test with an image, use:")
    print("  python test_model.py <path_to_image>")
    print("\nExample:")
    print("  python test_model.py data/test/trout/sample.jpg")
    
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

