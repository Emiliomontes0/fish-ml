# Fish Detection Application

A Spring Boot application that identifies fish species from uploaded images using machine learning.

## Project Overview

This application allows users to upload images of fish and get species identification using a trained deep learning model. If the model cannot confidently identify the fish, it references a database of known fish images.

## Architecture

1. **ML Training Pipeline** (Python)
   - Data preparation and preprocessing
   - Model training using transfer learning (ResNet/VGG)
   - Model evaluation and export

2. **Spring Boot Backend**
   - REST API for image upload
   - Model inference integration
   - Database for fish species reference

## Getting Started

### Prerequisites
- Java 17 or higher
- Maven 3.6+
- Python 3.8+
- PyTorch 2.0+ (with CUDA support for GPU training)

## Quick Start - Training the Model

**Step 1: Set up Python environment**
```bash
cd ml-training
pip install -r requirements.txt
```

**Step 2: Organize your fish images**

If you downloaded from Roboflow or similar, run:
```bash
python organize_roboflow.py /path/to/extracted/dataset
```

Or manually create directories for each species:
```bash
ml-training/data/raw/
├── bass/          # Add bass images here
├── trout/         # Add trout images here
├── salmon/        # Add salmon images here
└── [species]/     # Add more species...
```

**Step 3: Prepare the data**
```bash
python prepare_data.py
```
This resizes images and splits into train/validation/test sets.

**Step 4: Train the model**
```bash
python train.py
```
Training takes 10-60 minutes depending on dataset size.

**Step 5: Test your model**
```bash
python test_model.py path/to/test/image.jpg
```

📖 **Full training guide:** See [ml-training/README.md](ml-training/README.md)

## Dataset

Use fish images organized by species in `ml-training/data/raw/[species_name]/`. The model will be trained on these images.

### 🎯 Quick Dataset Options

**Recommended Free Datasets:**
- **[Roboflow Fish Dataset](https://public.roboflow.com/object-detection/fish)** - Easiest, 680 images
- **[OzFish Dataset](https://github.com/open-AIMS/ozfish)** - Largest, 80,000 images, 507 species
- **[KU-BD-Fish](https://data.mendeley.com/datasets/n9m5bywxwc)** - High quality, 940 images
- **[Fish Labeled Dataset](https://images.cv/dataset/ fish-image-classification-dataset)** - 23,200 images

**Note:** Any format works! We just need images organized by species in folders.

## Model Training

The training script uses transfer learning with pre-trained ResNet50 for efficient training on limited data.

### Features
- **Transfer Learning:** Uses ImageNet pre-trained weights
- **Data Augmentation:** Rotation, flipping, zooming for robustness  
- **Two-Phase Training:** Frozen base + fine-tuning for accuracy
- **Automatic Evaluation:** Generates confusion matrix and metrics
- **Best Model Saving:** Automatically saves highest accuracy model

## Documentation

- **[ML Training README](ml-training/README.md)** - Complete training pipeline guide ⭐ START HERE
- **[Root README](README.md)** - This file - Project overview

## Project Status

✅ ML Training Pipeline - Complete  
✅ Data Preparation Scripts - Complete  
✅ Model Training Implementation - Complete  
🔲 Spring Boot API Integration - Coming Next  
🔲 Database Setup - Coming Next  
🔲 Frontend Interface - Coming Next

