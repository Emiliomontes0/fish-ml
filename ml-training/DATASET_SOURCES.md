# Free Fish Image Datasets - Download Guide

Here are the **best free fish datasets** available for training your model:

## 🏆 Recommended Datasets

### 1. **OzFish Dataset** ⭐ (BEST OPTION)
- **Size:** ~80,000 images
- **Species:** 507 species
- **Labels:** Bounding boxes, species names
- **Source:** GitHub: https://github.com/open-AIMS/ozfish
- **Download:** Available via API or direct download
- **Why it's great:** Largest dataset, well-organized, many species

**Quick Start:**
```bash
# Clone the repository
git clone https://github.com/open-AIMS/ozfish.git
cd ozfish
# Follow their download instructions
```

---

### 2. **Fish Labeled Image Dataset**
- **Size:** 23,200 images
- **Format:** Annotated classification dataset
- **Source:** https://images.cv/dataset/fish-image-classification-dataset
- **Download:** Direct download or API
- **Why it's great:** Ready for classification, balanced classes

---

### 3. **KU-BD-Fish Dataset**
- **Size:** 940 images
- **Species:** 26 freshwater species
- **Format:** High-res with white background + segmented
- **Source:** https://data.mendeley.com/datasets/n9m5bywxwc
- **Download:** Direct download from Mendeley
- **Why it's great:** Clean, high-quality images

---

### 4. **DeepFish Dataset**
- **Size:** 40,000 images
- **Habitats:** 20 tropical Australian habitats
- **Labels:** Classification + segmentation + point annotations
- **Source:** https://alzayats.github.io/DeepFish/
- **Download:** Contact or API
- **Why it's great:** Underwater context, diverse environments

---

### 5. **Roboflow Fish Dataset**
- **Size:** 680 images (annotated)
- **Focus:** Object detection, ocean fish
- **Source:** https://public.roboflow.com/object-detection/fish
- **Download:** Direct download
- **Why it's great:** Easy download, good for starting

---

### 6. **Community Fish Detection Dataset**
- **Size:** Multiple source compilation
- **Source:** https://lila.science/datasets/community-fish-detection-dataset/
- **Download:** Various sources
- **Why it's great:** Diverse sources, community-driven

---

## 🎯 Quick Recommendation

**For your project, I recommend starting with:**

1. **OzFish** - For diversity and volume
2. **Roboflow** - For quick start (smaller but easy to download)
3. **KU-BD-Fish** - For high-quality samples

---

## 📥 Download Methods

### Method 1: Kaggle (Easiest)

Many fish datasets are also on Kaggle:

```bash
# Install Kaggle CLI
pip install kaggle

# Search for fish datasets
kaggle datasets list -s fish

# Download a dataset
kaggle datasets download [dataset-slug]
```

**Popular Kaggle fish datasets:**
- Search: "fish species classification"
- Search: "fish detection dataset"
- Search: "fish image dataset"

### Method 2: Direct Download

Most datasets provide:
- Download links on their websites
- Google Drive links
- Dropbox links
- Academic repositories

### Method 3: GitHub

Some datasets are hosted on GitHub:
```bash
git clone [repository-url]
cd [repository-name]
# Follow setup instructions
```

---

## 🔧 Dataset Organization Helper

After downloading, organize images into:
```
ml-training/data/raw/
├── bass/
├── trout/
├── salmon/
├── tuna/
└── [other_species]/
```

---

## 📋 Download Checklist

1. **Choose your dataset(s)**
   - Start with 1-2 datasets
   - Aim for 100-200 images per species minimum

2. **Download the data**
   - Follow each dataset's instructions
   - Note file locations

3. **Extract and organize**
   - Unzip/untar files
   - Move to `data/raw/` with species folders

4. **Quality check**
   - Remove duplicates
   - Verify image quality
   - Check labels are correct

5. **Prepare data**
   - Run: `python prepare_data.py`

---

## 💡 Pro Tips

1. **Start small:** Begin with 4-5 common species
2. **Mix datasets:** Combine multiple sources for diversity
3. **Quality over quantity:** Better to have 100 good images than 500 bad ones
4. **Check licenses:** Ensure commercial use is allowed if needed
5. **Balance classes:** Try to have similar image counts per species

---

## ⚠️ Licensing Notes

- Most academic datasets: Research use
- Some allow commercial use
- Always check individual dataset licenses
- Cite sources when publishing

---

## 🚀 Next Steps

1. Download from one of the datasets above
2. Organize images into species folders
3. Run `python prepare_data.py`
4. Train with `python train.py`

Need help with a specific dataset? Let me know which one you want to use!

