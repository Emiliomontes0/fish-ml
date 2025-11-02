# Fish Detection Model Training Guide

This guide walks you through training a fish species detection model for your Spring Boot application.

## Overview

We'll use **transfer learning** with a pre-trained ResNet50 model. This approach is perfect for fish detection because:
- Requires less data (hundreds instead of thousands of images per species)
- Trains faster than training from scratch
- Achieves good accuracy with proper data preparation

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Sufficient disk space** for your dataset and models (at least 10GB free)
3. **Fish images** organized by species

## Step-by-Step Training Process

### 1. Install Python Dependencies

```bash
cd ml-training
pip install -r requirements.txt
```

**Note:** TensorFlow installation may take a few minutes. If you encounter issues, try:
```bash
pip install --upgrade pip
pip install tensorflow==2.15.0
```

### 2. Organize Your Dataset

Create the following directory structure:

```
ml-training/
└── data/
    └── raw/
        ├── bass/              # Add your bass images here
        ├── trout/             # Add your trout images here
        ├── salmon/            # Add your salmon images here
        └── [other_species]/   # Add more species folders
```

**Key Requirements:**
- Create a folder for each species you want to identify
- Add 100-200+ images per species for best results
- Images can be JPG, JPEG, or PNG format
- Include diverse angles, lighting conditions, and backgrounds
- Remove duplicate and low-quality images

**Where to Get Fish Images:**
- Large Scale Fish Dataset
- Fishial.AI dataset
- iNaturalist (fish observations)
- Custom collected images
- Stock photo databases

### 3. Prepare the Data

Run the data preparation script:

```bash
python prepare_data.py
```

This script will:
- Load all images from `data/raw/`
- Resize them to 224x224 pixels
- Split into train (70%), validation (15%), and test (15%) sets
- Save processed images to `data/processed/`

**Expected Output:**
```
Found 4 species: ['bass', 'salmon', 'trout', 'tuna']
Loaded 150 images for bass
Split bass: Train=105, Val=22, Test=23
...
Data preparation complete!
```

### 4. Train the Model

Start training:

```bash
python train.py
```

**What happens during training:**
1. Model loads pre-trained ResNet50 weights
2. Adds custom layers for your fish species
3. Phase 1: Trains with frozen base model (faster)
4. Phase 2: Fine-tunes with unfrozen layers (better accuracy)
5. Saves the best model based on validation accuracy

**Expected Duration:**
- Small dataset (200-500 images): 10-30 minutes
- Medium dataset (500-2000 images): 30-60 minutes
- Large dataset (2000+ images): 1-3 hours

**You'll see output like:**
```
Building model with transfer learning...
Found 4 species: ['bass', 'salmon', 'trout', 'tuna']
Training samples: 420
Validation samples: 88
Test samples: 92

Starting training...
Epoch 1/50
  15/15 [====] - 45s 3s/step - loss: 1.234 - accuracy: 0.381 - val_loss: 1.112 - val_accuracy: 0.455
...
```

### 5. Evaluate Results

After training completes, check the results:

1. **Model files saved to `models/`:**
   - `best_model.h5` - Best model during training
   - `final_model.h5` - Final model after training
   - `model_info.json` - Class mappings and metadata
   - `training_history.png` - Training curves
   - `confusion_matrix.png` - Classification accuracy matrix

2. **Review Test Accuracy:**
   ```
   Test Results:
   Loss: 0.1234
   Top-1 Accuracy: 0.9234
   Top-3 Accuracy: 0.9789
   ```

3. **Check Confusion Matrix:**
   - Open `models/confusion_matrix.png`
   - Identify which species are confused with each other
   - If accuracy is low, add more training data for problematic species

### 6. Improving Accuracy

If your model accuracy is below 80%, try these strategies:

**Add More Data:**
- Collect more images for species with low accuracy
- Aim for 200+ images per species
- Ensure diversity in angles and conditions

**Increase Training Time:**
- Edit `train.py` and increase `epochs` parameter
- Add more fine-tuning epochs

**Data Augmentation:**
- Already enabled in the current setup
- Add more variations if needed

**Try Different Base Models:**
- ResNet50 (current)
- EfficientNetB3 (often more accurate)
- MobileNetV2 (smaller, faster)

## Integrating with Spring Boot

Once training is complete:

1. Copy the trained model to your Spring Boot resources:
   ```bash
   cp models/best_model.h5 ../src/main/resources/models/
   cp models/model_info.json ../src/main/resources/models/
   ```

2. The Spring Boot application will load and use this model for predictions

## Troubleshooting

### Out of Memory Error
- Reduce `batch_size` in `train.py` (e.g., from 32 to 16)
- Use smaller image size (e.g., from 224 to 128)

### Training is Too Slow
- Reduce number of epochs
- Skip Phase 2 fine-tuning
- Use a smaller base model (MobileNetV2)

### Low Accuracy
- Add more training data
- Check if images are properly labeled
- Verify train/val/test split is balanced

### Import Errors
- Ensure all requirements are installed
- Check Python version (3.8+)
- Try: `pip install --upgrade -r requirements.txt`

## Next Steps

After successful training:
1. Test the model with sample images
2. Deploy to your Spring Boot application
3. Create API endpoints for fish detection
4. Set up your database for reference images

## Questions?

Refer to:
- `prepare_data.py` - Data preprocessing implementation
- `train.py` - Model training implementation
- README.md - General project overview

