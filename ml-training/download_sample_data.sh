#!/bin/bash

# Sample script to help download fish images for training
# This is a template - you'll need to adapt it based on your data sources

echo "Fish Detection - Sample Data Download Helper"
echo "=============================================="
echo ""
echo "This script helps you organize your fish dataset."
echo "You'll need to manually download images and place them in the correct directories."
echo ""

# Create directory structure
echo "Creating directory structure..."

mkdir -p data/raw/bass
mkdir -p data/raw/trout
mkdir -p data/raw/salmon
mkdir -p data/raw/tuna
mkdir -p data/raw/carp
mkdir -p data/raw/catfish

echo "Directory structure created!"
echo ""

# Display instructions
echo "Next steps:"
echo "1. Download or collect fish images for each species"
echo "2. Place images in the corresponding directories:"
echo "   - data/raw/bass/ - Bass images"
echo "   - data/raw/trout/ - Trout images"
echo "   - data/raw/salmon/ - Salmon images"
echo "   - data/raw/tuna/ - Tuna images"
echo "   - data/raw/carp/ - Carp images"
echo "   - data/raw/catfish/ - Catfish images"
echo ""
echo "Recommendations:"
echo "- Aim for 100-200+ images per species"
echo "- Use diverse angles and lighting conditions"
echo "- Remove duplicate and low-quality images"
echo ""
echo "Suggested data sources:"
echo ""
echo "🌟 BEST OPTIONS:"
echo "1. Roboflow Fish Dataset (Easiest):"
echo "   https://public.roboflow.com/object-detection/fish"
echo ""
echo "2. OzFish Dataset (Largest):"
echo "   https://github.com/open-AIMS/ozfish"
echo ""
echo "3. Fish Labeled Dataset:"
echo "   https://images.cv/dataset/fish-image-classification-dataset"
echo ""
echo "4. KU-BD-Fish Dataset:"
echo "   https://data.mendeley.com/datasets/n9m5bywxwc"
echo ""
echo "📖 For detailed instructions, see:"
echo "   - DATASET_QUICK_START.md"
echo "   - DATASET_SOURCES.md"
echo ""
echo "Once you have images, run:"
echo "  python prepare_data.py"
echo "  python train.py"
echo ""

