"""
Helper script to organize Roboflow-style COCO/YOLO datasets into species folders.

This script reads the annotation files and organizes images by species.
"""

import os
import json
import shutil
from pathlib import Path
from tqdm import tqdm

def read_coco_annotations(json_path):
    """Read COCO annotation file and extract category information."""
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    # Create mapping from image_id to category_id to category_name
    image_to_category = {}
    category_names = {}
    
    # Build category name lookup
    for category in data.get('categories', []):
        category_names[category['id']] = category['name']
    
    # Map images to categories
    for annotation in data.get('annotations', []):
        image_id = annotation['image_id']
        category_id = annotation['category_id']
        image_to_category[image_id] = category_id
    
    # Get image info
    image_info = {}
    for image in data.get('images', []):
        image_info[image['id']] = image
    
    return image_to_category, category_names, image_info

def organize_roboflow_dataset(source_dir, output_dir='data/raw'):
    """
    Organize Roboflow COCO/YOLO dataset into species folders.
    
    Args:
        source_dir: Directory containing train/, valid/, test/ folders
        output_dir: Where to save organized images (default: data/raw)
    """
    print("\n" + "=" * 70)
    print("  Organizing Roboflow Dataset by Species")
    print("=" * 70 + "\n")
    
    # Check if source directory exists
    if not os.path.exists(source_dir):
        print(f"❌ Error: Source directory not found: {source_dir}")
        print(f"   Please provide the path to your extracted dataset.")
        return False
    
    # Check for annotation files
    annotation_files = []
    for split in ['train', 'valid', 'test']:
        split_path = os.path.join(source_dir, split)
        if os.path.exists(split_path):
            json_file = os.path.join(split_path, '_annotations.coco.json')
            if os.path.exists(json_file):
                annotation_files.append((split, json_file))
                print(f"✅ Found {split} annotations")
            else:
                print(f"⚠️  No annotation file found in {split}/")
    
    if not annotation_files:
        print("\n❌ No annotation files found!")
        print("   Expected: train/_annotations.coco.json")
        print("\n   This script requires COCO annotation files.")
        print("   If your dataset has a different structure, you may need to")
        print("   manually organize the images by species.")
        return False
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Process each split
    all_categories = set()
    images_organized = {}
    
    for split, json_path in annotation_files:
        print(f"\n📂 Processing {split} split...")
        
        # Read annotations
        image_to_category, category_names, image_info = read_coco_annotations(json_path)
        
        # Track categories
        all_categories.update(category_names.values())
        
        # Organize images
        split_dir = os.path.dirname(json_path)
        split_images = 0
        
        for image_id, category_id in tqdm(image_to_category.items(), desc=f"  Organizing {split} images"):
            if image_id not in image_info:
                continue
            
            image_file = image_info[image_id]['file_name']
            category_name = category_names[category_id]
            
            # Clean category name (remove spaces, special chars for folder names)
            clean_category = category_name.strip().replace(' ', '_').lower()
            
            # Source and destination paths
            source_path = os.path.join(split_dir, image_file)
            dest_folder = os.path.join(output_dir, clean_category)
            dest_path = os.path.join(dest_folder, image_file)
            
            # Create species folder and copy image
            if os.path.exists(source_path):
                os.makedirs(dest_folder, exist_ok=True)
                
                # Handle duplicate filenames
                if os.path.exists(dest_path):
                    base, ext = os.path.splitext(image_file)
                    counter = 1
                    while os.path.exists(dest_path):
                        image_file = f"{base}_{counter}{ext}"
                        dest_path = os.path.join(dest_folder, image_file)
                        counter += 1
                
                shutil.copy2(source_path, dest_path)
                split_images += 1
        
        print(f"   ✅ Organized {split_images} images from {split}")
        images_organized[split] = split_images
    
    # Summary
    print("\n" + "=" * 70)
    print("  Organization Complete!")
    print("=" * 70 + "\n")
    
    print(f"📊 Summary:")
    print(f"   Species found: {len(all_categories)}")
    print(f"   Total images organized: {sum(images_organized.values())}")
    print(f"\n📁 Species folders created:")
    for category in sorted(all_categories):
        clean_category = category.strip().replace(' ', '_').lower()
        count = len(os.listdir(os.path.join(output_dir, clean_category)))
        print(f"   - {clean_category}: {count} images")
    
    print(f"\n✅ Images organized in: {output_dir}")
    print("\n🎯 Next steps:")
    print("   1. Verify the organization looks correct")
    print("   2. Run: python prepare_data.py")
    print("   3. Run: python train.py")
    print("\n")
    
    return True

def main():
    """Main function."""
    import sys
    
    print("\n🐟 Roboflow Dataset Organizer")
    print("=" * 70)
    
    # Get source directory
    if len(sys.argv) > 1:
        source_dir = sys.argv[1]
    else:
        print("\nUsage: python organize_roboflow.py <path_to_extracted_dataset>")
        print("\nExample:")
        print("   python organize_roboflow.py ~/Downloads/fish-dataset")
        print("\nThe script will look for _annotations.coco.json files in:")
        print("   - <source_dir>/train/")
        print("   - <source_dir>/valid/")
        print("   - <source_dir>/test/")
        print("\nIf your dataset is in the current directory:")
        print("   python organize_roboflow.py .")
        return
    
    organize_roboflow_dataset(source_dir)

if __name__ == "__main__":
    main()

