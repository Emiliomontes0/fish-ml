# Fish Detection - ML Training Pipeline

Complete machine learning pipeline for training a fish species identification model.

## 📁 Directory Structure

```
ml-training/
├── data/
│   ├── raw/                    # Your original fish images
│   │   ├── bass/
│   │   ├── trout/
│   │   ├── salmon/
│   │   └── [species_name]/
│   ├── processed/              # Preprocessed images (auto-generated)
│   │   ├── train/
│   │   ├── validation/
│   │   └── test/
│   └── README.md
├── models/                     # Trained models (auto-generated)
│   ├── best_model.h5
│   ├── final_model.h5
│   ├── model_info.json
│   ├── training_history.png
│   └── confusion_matrix.png
├── prepare_data.py            # Data preprocessing script
├── train.py                   # Model training script
├── test_model.py              # Test trained model
├── download_sample_data.sh    # Data organization helper
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── TRAINING_GUIDE.md          # Detailed training instructions
└── DATA_COLLECTION.md         # Data collection guidelines
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Organize Your Data

Create directories and add your fish images:

```bash
./download_sample_data.sh

# Then add images to:
# data/raw/bass/
# data/raw/trout/
# data/raw/salmon/
# etc.
```

**Requirements:**
- 100-200+ images per species
- Organize in folders by species name
- JPG, PNG, or JPEG format

### 3. Prepare Data

```bash
python prepare_data.py
```

This will:
- Resize images to 224x224
- Split into train/validation/test sets
- Save processed data

### 4. Train Model

```bash
python train.py
```

Training includes:
- Transfer learning with ResNet50
- Data augmentation
- Two-phase training (frozen + fine-tuned)
- Automatic best model saving
- Performance metrics

**Expected duration:** 10-60 minutes depending on dataset size

### 5. Test Model

```bash
# Test with any image
python test_model.py path/to/image.jpg

# Or test with sample from test set
python test_model.py
```

## 📊 Model Architecture

- **Base Model:** ResNet50 (pre-trained on ImageNet)
- **Transfer Learning:** Freeze base → Train head → Fine-tune
- **Input Size:** 224x224x3
- **Output:** Softmax probabilities for each species

## 📈 Training Process

1. **Phase 1:** Train classifier layers with frozen ResNet50
   - Fast training
   - Learns species-specific features
   
2. **Phase 2:** Fine-tune top layers of ResNet50
   - Improves accuracy
   - Adapts to fish-specific features

3. **Monitoring:**
   - Best model saved based on validation accuracy
   - Early stopping to prevent overfitting
   - Learning rate reduction on plateau

## 📋 Requirements

- Python 3.8+
- TensorFlow 2.15+
- At least 4GB RAM
- Recommended: GPU for faster training

## 📦 What You'll Get

After training, you'll have:

- `best_model.h5` - Best performing model
- `final_model.h5` - Final trained model
- `model_info.json` - Class mappings and metadata
- `training_history.png` - Training curves
- `confusion_matrix.png` - Classification results

## 🔧 Configuration

Edit training parameters in `train.py`:

```python
classifier = FishSpeciesClassifier(
    data_dir='data/processed',
    model_dir='models',
    img_size=(224, 224),      # Image dimensions
    batch_size=32,            # Batch size
    epochs=50                 # Training epochs
)
```

## 📚 Documentation

- **TRAINING_GUIDE.md** - Step-by-step training walkthrough
- **DATA_COLLECTION.md** - Guidelines for collecting fish images
- **data/README.md** - Dataset organization details

## 🎯 Expected Performance

With a good dataset (200+ images per species):

- **Top-1 Accuracy:** 85-95%
- **Top-3 Accuracy:** 95-99%

## ⚠️ Common Issues

### Out of Memory
- Reduce batch_size in train.py
- Use smaller image size

### Low Accuracy
- Add more training data
- Increase number of epochs
- Try a different base model

### Import Errors
- Verify Python 3.8+ is installed
- Run: `pip install --upgrade -r requirements.txt`

## 🔄 Integration with Spring Boot

After training:

1. Copy model files to Spring Boot resources:
   ```bash
   cp models/best_model.h5 ../src/main/resources/models/
   cp models/model_info.json ../src/main/resources/models/
   ```

2. The Spring Boot app will load and use the model for API predictions

## 📝 Next Steps

1. ✅ Set up dataset
2. ✅ Train model
3. ✅ Evaluate results
4. 🔲 Integrate with Spring Boot API
5. 🔲 Deploy application
6. 🔲 Add database for reference images

## 💡 Tips

- Start with 4-5 species to validate approach
- Use diverse, high-quality images
- Monitor confusion matrix for improvement areas
- Expand dataset based on model weaknesses
- Consider domain adaptation for specific use cases

## 🤝 Resources

- Fishial.AI - Open source fish identification
- Large Scale Fish Dataset
- iNaturalist - Community observations
- TensorFlow Transfer Learning Guide

## 📄 License

This training pipeline is part of the Fish Detection Application project.

