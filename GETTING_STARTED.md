# Getting Started - Fish Detection Application

Welcome! This guide will help you train your first fish detection model.

## 🎯 What You've Got

A complete **machine learning training pipeline** ready to identify fish species from images using transfer learning.

## 📋 Prerequisites

Make sure you have installed:

- ✅ Python 3.8 or higher
- ✅ pip (Python package manager)
- ✅ At least 10GB free disk space
- ⚠️ GPU recommended but not required

Check Python version:
```bash
python --version
# Should show 3.8.x or higher
```

## 🚀 Your First Model in 5 Steps

### Step 1: Install Python Dependencies (5 minutes)

```bash
cd ml-training
pip install -r requirements.txt
```

⚠️ **Tip:** If you get errors, try:
```bash
pip install --upgrade pip
pip install tensorflow==2.15.0
```

### Step 2: Get Your Fish Images (Variable time)

You need fish images organized by species. Here are quick options:

**Option A: Use Sample Data**
1. Find a public fish dataset online
2. Download images for 4-5 species
3. Place them in folders like:
```
ml-training/data/raw/
├── bass/      (put bass images here)
├── trout/     (put trout images here)
├── salmon/    (put salmon images here)
└── tuna/      (put tuna images here)
```

**Option B: Download from Public Sources**

Suggested sources:
- **Large Scale Fish Dataset** - Google it, many research datasets available
- **Fishial.AI** - fishial.ai (open source dataset)
- **Kaggle** - Search "fish species dataset"
- **iNaturalist** - Community observations

**Minimum requirement:** 100 images per species for decent results.

### Step 3: Prepare Your Data (2-5 minutes)

```bash
python prepare_data.py
```

This will:
- ✅ Resize all images to 224x224
- ✅ Split into train (70%), validation (15%), test (15%)
- ✅ Save processed images

**Expected output:**
```
Found 4 species: ['bass', 'salmon', 'trout', 'tuna']
Loaded 150 images for bass
Split bass: Train=105, Val=22, Test=23
...
Data preparation complete!
```

### Step 4: Train Your Model (10-60 minutes)

```bash
python train.py
```

⏱️ **How long?**
- Small dataset (400 images): ~10 minutes
- Medium dataset (1000 images): ~30 minutes  
- Large dataset (2000+ images): ~60 minutes

**What's happening:**
- Model downloads pre-trained weights (first time only)
- Trains on your fish images
- Automatically saves the best model
- Generates performance reports

**You'll see progress like:**
```
Epoch 1/50
  15/15 [====] - 45s 3s/step - loss: 1.234 - accuracy: 0.381
Epoch 2/50
  15/15 [====] - 42s 3s/step - loss: 0.987 - accuracy: 0.567
...
Test Results:
Top-1 Accuracy: 0.9234  🎉
```

### Step 5: Test Your Model (1 minute)

Test with a sample image:
```bash
python test_model.py data/processed/test/bass/sample.jpg
```

**Expected output:**
```
Fish Species Prediction Results
==================================================
bass: 95.23%
trout: 3.12%
salmon: 1.45%
tuna: 0.20%
```

## 🎉 Success!

Your model is trained! You should now have:

```
ml-training/models/
├── best_model.h5           # Your trained model
├── final_model.h5          # Final version
├── model_info.json         # Species mappings
├── training_history.png    # Training curves
└── confusion_matrix.png    # How well it performs
```

## 📊 Understanding Your Results

### Confusion Matrix
Open `models/confusion_matrix.png` to see:
- Which species are confused with each other
- Where to add more training data

### Training History
Open `models/training_history.png` to see:
- Training progress over time
- If model is overfitting

### Accuracy Scores
```
Top-1 Accuracy: How often #1 prediction is correct
Top-3 Accuracy: How often correct species is in top 3
```

**Good performance:**
- Top-1: 80%+ ✅
- Top-1: 90%+ 🎉
- Top-1: 95%+ 🌟

## 🔧 Troubleshooting

### Problem: "No module named tensorflow"
**Solution:**
```bash
pip install tensorflow==2.15.0
```

### Problem: "Out of memory" error
**Solution:**
1. Edit `ml-training/train.py`
2. Change `batch_size=32` to `batch_size=16`
3. Run training again

### Problem: Low accuracy (<70%)
**Solutions:**
1. Add more training images (aim for 200+ per species)
2. Check image quality (remove blurry/duplicate images)
3. Ensure good diversity (angles, lighting, backgrounds)

### Problem: "No classes found"
**Solution:**
Run `prepare_data.py` first, then `train.py`

### Problem: Training too slow
**Solutions:**
- Reduce epochs in `train.py` (change from 50 to 30)
- Skip Phase 2 fine-tuning
- Use a GPU if available

## 📚 Next Steps

After successful training:

1. **Review Results**
   - Check confusion matrix for weaknesses
   - Identify which species need more data

2. **Improve Your Model**
   - Add more images for low-performing species
   - Retrain with improved dataset

3. **Integrate with Spring Boot** (Coming next!)
   - Load model in Java application
   - Create REST API for predictions
   - Deploy your app

4. **Explore Advanced Features**
   - Try different base models (EfficientNet, MobileNet)
   - Experiment with hyperparameters
   - Add more species

## 📖 Need More Help?

- **Detailed Training Guide:** [ml-training/TRAINING_GUIDE.md](ml-training/TRAINING_GUIDE.md)
- **Data Collection Tips:** [ml-training/DATA_COLLECTION.md](ml-training/DATA_COLLECTION.md)
- **Pipeline Documentation:** [ml-training/README.md](ml-training/README.md)

## 💡 Tips for Success

1. **Start Small:** Begin with 4-5 species to learn the process
2. **Quality Over Quantity:** Better to have 100 good images than 500 bad ones
3. **Be Patient:** First training can take time as TensorFlow downloads weights
4. **Iterate:** Train → Evaluate → Add data → Retrain
5. **Monitor Progress:** Check confusion matrix to identify issues

## 🎓 Learning Resources

- TensorFlow Transfer Learning: Official tutorials
- ResNet50 Architecture: Deep learning fundamentals
- Image Classification: Best practices guide
- Data Augmentation: Improving model robustness

Good luck training your fish detection model! 🐟

