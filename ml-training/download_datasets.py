"""
Helper script to download and organize fish image datasets.

This script helps download from various sources and organize images.
"""

import os
import sys
import shutil
from pathlib import Path
import zipfile
import subprocess

class DatasetDownloader:
    def __init__(self, output_dir='data/raw'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def print_header(self, title):
        """Print formatted header."""
        print("\n" + "=" * 70)
        print(f"  {title}")
        print("=" * 70 + "\n")
    
    def show_instructions(self):
        """Show download instructions for each dataset."""
        self.print_header("Available Free Fish Datasets")
        
        datasets = [
            {
                "name": "OzFish Dataset (RECOMMENDED)",
                "info": "~80,000 images, 507 species",
                "source": "https://github.com/open-AIMS/ozfish",
                "steps": [
                    "git clone https://github.com/open-AIMS/ozfish.git",
                    "cd ozfish",
                    "Follow their setup instructions"
                ]
            },
            {
                "name": "Roboflow Fish Dataset",
                "info": "680 images, easy download",
                "source": "https://public.roboflow.com/object-detection/fish",
                "steps": [
                    "Visit: https://public.roboflow.com/object-detection/fish",
                    "Click 'Download'",
                    "Extract to this directory"
                ]
            },
            {
                "name": "Fish Labeled Dataset",
                "info": "23,200 images, well-annotated",
                "source": "https://images.cv/dataset/fish-image-classification-dataset",
                "steps": [
                    "Visit: https://images.cv/dataset/fish-image-classification-dataset",
                    "Sign up for free",
                    "Download dataset"
                ]
            },
            {
                "name": "KU-BD-Fish Dataset",
                "info": "940 images, 26 species, high quality",
                "source": "https://data.mendeley.com/datasets/n9m5bywxwc",
                "steps": [
                    "Visit: https://data.mendeley.com/datasets/n9m5bywxwc",
                    "Click 'Download'",
                    "Extract archive"
                ]
            },
            {
                "name": "DeepFish Dataset",
                "info": "40,000 images, underwater context",
                "source": "https://alzayats.github.io/DeepFish/",
                "steps": [
                    "Visit: https://alzayats.github.io/DeepFish/",
                    "Request access",
                    "Download and extract"
                ]
            }
        ]
        
        for i, dataset in enumerate(datasets, 1):
            print(f"{i}. {dataset['name']}")
            print(f"   {dataset['info']}")
            print(f"   Source: {dataset['source']}")
            print(f"   Steps:")
            for step in dataset['steps']:
                print(f"     - {step}")
            print()
        
        print("=" * 70)
    
    def check_kaggle_installed(self):
        """Check if Kaggle CLI is installed."""
        try:
            subprocess.run(['kaggle', '--version'], 
                         capture_output=True, check=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    def download_from_kaggle(self):
        """Help download from Kaggle."""
        print("\n📦 Kaggle Dataset Download Helper")
        print("-" * 70)
        
        if not self.check_kaggle_installed():
            print("❌ Kaggle CLI not installed.")
            print("\nTo install:")
            print("1. Install: pip install kaggle")
            print("2. Setup API token:")
            print("   - Go to: https://www.kaggle.com/account")
            print("   - Create API token")
            print("   - Save to: ~/.kaggle/kaggle.json")
            return False
        
        print("✅ Kaggle CLI is installed!")
        print("\nSearch for fish datasets:")
        print("  kaggle datasets list -s fish")
        print("\nDownload a dataset:")
        print("  kaggle datasets download [dataset-slug]")
        print("\nExample dataset slugs to try:")
        print("  - fish-species-classification")
        print("  - fish-dataset")
        print("  - fish-image-classification")
        
        return True
    
    def organize_images(self, source_dir):
        """Help organize downloaded images."""
        print("\n📁 Image Organization Helper")
        print("-" * 70)
        
        if not os.path.exists(source_dir):
            print(f"❌ Directory not found: {source_dir}")
            return False
        
        print(f"📂 Scanning: {source_dir}")
        
        # Look for images
        extensions = ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']
        image_files = []
        
        for root, dirs, files in os.walk(source_dir):
            for file in files:
                if any(file.endswith(ext) for ext in extensions):
                    image_files.append(os.path.join(root, file))
        
        print(f"✅ Found {len(image_files)} images")
        
        if len(image_files) == 0:
            print("\nNo images found. Make sure you've downloaded the dataset.")
            return False
        
        print("\nNext steps:")
        print("1. Manually organize images by species into folders:")
        print(f"   {self.output_dir}/bass/")
        print(f"   {self.output_dir}/trout/")
        print(f"   {self.output_dir}/salmon/")
        print("2. Then run: python prepare_data.py")
        
        return True
    
    def extract_zip(self, zip_path):
        """Extract a zip file."""
        print(f"\n📦 Extracting: {zip_path}")
        
        if not os.path.exists(zip_path):
            print(f"❌ File not found: {zip_path}")
            return False
        
        try:
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(self.output_dir)
            print("✅ Extraction complete!")
            return True
        except Exception as e:
            print(f"❌ Error extracting: {e}")
            return False

def main():
    """Main function."""
    downloader = DatasetDownloader()
    
    print("\n" + "=" * 70)
    print("  FISH IMAGE DATASET DOWNLOAD HELPER")
    print("=" * 70)
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "list":
            downloader.show_instructions()
        
        elif command == "kaggle":
            downloader.download_from_kaggle()
        
        elif command == "organize":
            source_dir = sys.argv[2] if len(sys.argv) > 2 else "."
            downloader.organize_images(source_dir)
        
        elif command == "extract":
            zip_path = sys.argv[2] if len(sys.argv) > 2 else None
            if zip_path:
                downloader.extract_zip(zip_path)
            else:
                print("Usage: python download_datasets.py extract <zip_file>")
        
        else:
            print(f"Unknown command: {command}")
            show_usage()
    
    else:
        show_usage()

def show_usage():
    """Show usage instructions."""
    print("\n📚 Available Commands:")
    print("-" * 70)
    print("  list       - Show all available datasets")
    print("  kaggle     - Kaggle download helper")
    print("  organize   - Organize images from downloaded dataset")
    print("  extract    - Extract zip file to data/raw/")
    print("\n📖 Examples:")
    print("-" * 70)
    print("  python download_datasets.py list")
    print("  python download_datasets.py kaggle")
    print("  python download_datasets.py organize ./downloaded_dataset")
    print("  python download_datasets.py extract dataset.zip")
    print("\n📝 Note:")
    print("-" * 70)
    print("  This script shows recommended datasets and provides helpers.")
    print("  You need to download datasets manually from the provided URLs.")
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()

