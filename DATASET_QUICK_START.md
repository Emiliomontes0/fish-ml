# Dataset Quick Start Guide

The fastest way to get your fish images for training!

## 🎯 Recommended: Start with Roboflow (Easiest)

**Why Roboflow?**
- ✅ 680 images ready to use
- ✅ Easy download process
- ✅ Well-organized
- ✅ Perfect for getting started

### Steps:

1. **Visit the dataset page:**
   ```
   https://public.roboflow.com/object-detection/fish
   ```

2. **Click "Download" button**

3. **Choose format:**
   - Select **"YOLO"** or **"COCO"** format (doesn't matter which)
   - ⚠️ Any format works! You'll reorganize images by species anyway

4. **Download and Extract:**
   ```bash
   cd ml-training
   unzip fish.zip  # or whatever the file is named
   ```

5. **Organize the images:**
   
   You'll need to organize images by species. The exact species names will depend on the dataset you download.
   
   ```bash
   mkdir -p data/raw/{bass,trout,salmon,tuna}
   # Move images into their respective folders
   ```

6. **Prepare data:**
   ```bash
   python prepare_data.py
   ```

---

## 🏆 Best Overall: OzFish Dataset

**Why OzFish?**
- ✅ Largest dataset (80,000 images!)
- ✅ Most species (507 species)
- ✅ Well-maintained
- ✅ Active project

### Steps:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/open-AIMS/ozfish.git
   cd ozfish
   ```

2. **Follow their setup instructions** (check README in the repo)

3. **Download the data** using their provided scripts

4. **Organize by species** into `ml-training/data/raw/`

---

## 🚀 Alternative: KU-BD Fish (High Quality)

**Why KU-BD Fish?**
- ✅ Very clean, high-quality images
- ✅ White background (easy to process)
- ✅ Good for proof of concept
- ✅ Relatively small (940 images)

### Steps:

1. **Visit:**
   ```
   https://data.mendeley.com/datasets/n9m5bywxwc
   ```

2. **Click "Download all files"**

3. **Extract the archive**

4. **Organize images** by species folders

---

## 🎨 My Recommendation for You

**Start with Roboflow because:**
1. Fastest to download
2. Easiest to get working
3. Good for learning the process
4. Can add more data later

**Then add OzFish later for:**
1. More species
2. Better accuracy
3. Production-ready model

---

## 📋 Quick Checklist

- [ ] Choose a dataset (start with Roboflow!)
- [ ] Download the files
- [ ] Extract to a temporary folder
- [ ] Create species folders in `ml-training/data/raw/`
- [ ] Move images to their species folders
- [ ] Run `python prepare_data.py`
- [ ] Run `python train.py`

---

## 🐟 What Species to Start With?

I recommend starting with **4-5 common species**:

1. **Bass** (Largemouth Bass)
2. **Trout** (Rainbow Trout)
3. **Salmon** (Atlantic Salmon)
4. **Tuna** (Yellowfin Tuna)
5. **Carp** (Common Carp)

These are popular, well-represented in most datasets, and easy to distinguish.

---

## ⚡ Fastest Path (Copy-Paste These Commands)

```bash
# 1. Go to training directory
cd ml-training

# 2. Create species folders
mkdir -p data/raw/{bass,trout,salmon,tuna}

# 3. Download Roboflow dataset manually from browser
# Visit: https://public.roboflow.com/object-detection/fish

# 4. Extract downloaded file
# unzip ~/Downloads/fish.zip  (adjust path)

# 5. Move images to species folders manually
# (See DATASET_SOURCES.md for organizing tips)

# 6. Once organized, prepare data
python prepare_data.py

# 7. Train your model!
python train.py
```

---

## ❓ Need More Help?

- **All datasets:** See `ml-training/DATASET_SOURCES.md`
- **Training guide:** See `ml-training/TRAINING_GUIDE.md`
- **General help:** See `GETTING_STARTED.md`

---

## 💡 Pro Tips

1. **Start small:** 4-5 species is plenty to begin with
2. **Add more later:** You can always expand your dataset
3. **Quality matters:** Make sure images are clear
4. **Organize carefully:** Correct folder names = correct labels

Good luck! Once you have your images organized, you're ready to train! 🐟🎉

