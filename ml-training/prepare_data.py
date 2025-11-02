"""
Fish Image Data Preparation Script

This script:
1. Loads raw fish images from organized directories
2. Preprocesses and normalizes images
3. Splits data into train/validation/test sets
4. Saves processed images in the correct format
"""

import os
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split
import shutil
from pathlib import Path
from tqdm import tqdm

class FishDataPreprocessor:
    def __init__(self, raw_data_dir='data/raw', processed_data_dir='data/processed', 
                 img_size=(224, 224), test_size=0.2, val_size=0.1):
        """
        Initialize the data preprocessor.
        
        Args:
            raw_data_dir: Directory containing raw fish images organized by species
            processed_data_dir: Directory to save processed images
            img_size: Target image size (width, height)
            test_size: Proportion of data for test set
            val_size: Proportion of remaining data for validation set
        """
        self.raw_data_dir = raw_data_dir
        self.processed_data_dir = processed_data_dir
        self.img_size = img_size
        self.test_size = test_size
        self.val_size = val_size
        self.classes = []
        
        # Create processed directory structure
        for split in ['train', 'validation', 'test']:
            os.makedirs(os.path.join(processed_data_dir, split), exist_ok=True)
    
    def get_species_classes(self):
        """Discover all species (classes) from directory structure."""
        if not os.path.exists(self.raw_data_dir):
            print(f"Raw data directory not found: {self.raw_data_dir}")
            return []
        
        self.classes = [d for d in os.listdir(self.raw_data_dir) 
                       if os.path.isdir(os.path.join(self.raw_data_dir, d))]
        self.classes = sorted(self.classes)
        
        print(f"Found {len(self.classes)} species: {self.classes}")
        return self.classes
    
    def load_images_for_species(self, species_name):
        """Load all images for a given species."""
        species_path = os.path.join(self.raw_data_dir, species_name)
        images = []
        filenames = []
        
        # Supported image formats
        extensions = ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']
        
        for filename in os.listdir(species_path):
            if any(filename.endswith(ext) for ext in extensions):
                img_path = os.path.join(species_path, filename)
                try:
                    img = Image.open(img_path).convert('RGB')
                    images.append(img)
                    filenames.append(filename)
                except Exception as e:
                    print(f"Error loading {img_path}: {e}")
        
        print(f"Loaded {len(images)} images for {species_name}")
        return images, filenames
    
    def process_image(self, img):
        """Resize and normalize image."""
        # Resize to target size
        img_resized = img.resize(self.img_size, Image.Resampling.LANCZOS)
        return img_resized
    
    def split_and_save_images(self, species_name, images, filenames):
        """Split images into train/val/test and save to disk."""
        # Create species directories in each split
        for split in ['train', 'validation', 'test']:
            species_split_dir = os.path.join(self.processed_data_dir, split, species_name)
            os.makedirs(species_split_dir, exist_ok=True)
        
        # Split data
        train_imgs, test_imgs, train_names, test_names = train_test_split(
            images, filenames, test_size=self.test_size, random_state=42
        )
        
        val_imgs, test_imgs, val_names, test_names = train_test_split(
            test_imgs, test_names, test_size=0.5, random_state=42  # Split test into val and test
        )
        
        # Save images to respective directories
        splits = [
            ('train', train_imgs, train_names),
            ('validation', val_imgs, val_names),
            ('test', test_imgs, test_names)
        ]
        
        for split_name, split_imgs, split_names in splits:
            for img, filename in zip(split_imgs, split_names):
                processed_img = self.process_image(img)
                save_path = os.path.join(
                    self.processed_data_dir, split_name, species_name, filename
                )
                processed_img.save(save_path, quality=95)
        
        print(f"Split {species_name}: Train={len(train_imgs)}, Val={len(val_imgs)}, Test={len(test_imgs)}")
    
    def prepare_all_species(self):
        """Process all species in the dataset."""
        species = self.get_species_classes()
        
        if not species:
            print("No species found. Please add images to data/raw/[species_name]/")
            return
        
        total_images = 0
        for species_name in tqdm(species, desc="Processing species"):
            images, filenames = self.load_images_for_species(species_name)
            
            if len(images) < 10:
                print(f"Warning: {species_name} has less than 10 images. Consider adding more.")
                continue
            
            self.split_and_save_images(species_name, images, filenames)
            total_images += len(images)
        
        print(f"\nData preparation complete!")
        print(f"Total images processed: {total_images}")
        print(f"Classes: {len(species)}")
        print(f"\nProcessed data saved to: {self.processed_data_dir}")

def main():
    """Main execution function."""
    print("Starting fish image data preparation...")
    
    preprocessor = FishDataPreprocessor()
    preprocessor.prepare_all_species()
    
    print("\nData preparation complete. You can now train the model.")

if __name__ == "__main__":
    main()

