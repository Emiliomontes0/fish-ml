# Dataset Download Format Guide

Quick guide on which format to download for each dataset.

## 🎯 General Rule

**For our training pipeline, you need:**
- ✅ **Images** in JPG, PNG, or JPEG format
- ✅ **Organized by species** in separate folders
- ❌ **No annotation files** needed (we don't use bounding boxes)

Our pipeline uses **image classification**, not object detection, so simpler formats are better!

---

## 📦 Format Recommendations by Dataset

### 1. **Roboflow Fish Dataset**

**Choose:** `YOLO` format OR `COCO` format  
**Avoid:** Roboflow format (has extra metadata)

**Why:** Both include the images + labels, which is what we need.

**After Download:**
```
fish-dataset/
├── train/              # Images here
│   └── images/
├── valid/
│   └── images/
└── test/
    └── images/
```

**What you'll do:** Copy images from these folders and organize by species into `data/raw/species_name/`

---

### 2. **OzFish Dataset**

**Format:** Usually comes in structured folders  
**Download:** Follow their GitHub instructions

**Structure:**
```
ozfish/
├── species_1/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ...
├── species_2/
│   └── ...
```

**What you'll do:** Already organized! Just move species folders to `data/raw/`

---

### 3. **KU-BD-Fish Dataset**

**Format:** Raw images (white background) OR segmented  
**Recommend:** Raw images

**Why:** Raw images are easier to work with and more similar to real-world photos.

**Structure:**
```
KU-BD-Fish/
├── Raw Images/
│   ├── Species1/
│   ├── Species2/
│   └── ...
```

**What you'll do:** Copy species folders to `data/raw/`

---

### 4. **Fish Labeled Dataset**

**Format:** Usually comes as classification dataset  
**Download:** Standard zip with folders

**Structure:**
```
fish_dataset/
├── class1/
├── class2/
└── ...
```

**What you'll do:** Already perfect! Copy to `data/raw/`

---

### 5. **DeepFish Dataset**

**Format:** Multiple format options  
**Choose:** Classification labels (not segmentation)

**Why:** We need species classification, not pixel-level segmentation.

**After Download:**
```
deepfish/
├── train/
│   ├── species_1/
│   ├── species_2/
│   └── ...
```

---

## 🔍 What Our Pipeline Expects

Your final structure should look like this:

```
ml-training/
└── data/
    └── raw/
        ├── bass/          # Put bass images here
        │   ├── img1.jpg
        │   ├── img2.jpg
        │   └── ...
        ├── trout/         # Put trout images here
        │   └── ...
        ├── salmon/        # Put salmon images here
        │   └── ...
        └── [species]/     # More species...
```

**Key points:**
- ✅ Each species gets its own folder
- ✅ Folder name = species name
- ✅ Images can be .jpg, .jpeg, or .png
- ✅ No subfolders needed inside species folders

---

## 📋 Format Conversion Cheat Sheet

After downloading, you might need to reorganize:

### From YOLO/COCO (Roboflow):
```bash
# YOLO format has labels folder, we ignore it
# Just copy images from train/images/, valid/images/, test/images/
# Group them by species based on annotation files if needed
```

### From Object Detection Dataset:
```bash
# If dataset has bounding box labels, that's fine
# We'll only use the images, annotations are ignored
# Just organize images by species
```

### From Segmentation Dataset:
```bash
# If dataset has mask files, ignore them
# Only use the original images
# Organize by species
```

---

## ⚡ Quick Decision Guide

**Not sure which format?**

1. **First-time users:** Download **YOLO or COCO** from Roboflow
2. **Want high quality:** Get **raw images** from KU-BD-Fish
3. **Want most species:** Download **OzFish** in any format
4. **Just want to test:** Any format works, you'll reorganize anyway!

---

## 🛠️ After Download Checklist

After downloading any dataset:

- [ ] Extract the files
- [ ] Find where the images are stored
- [ ] Create species folders in `ml-training/data/raw/`
- [ ] Copy images to appropriate species folders
- [ ] Verify you have 50+ images per species
- [ ] Run `python prepare_data.py`

---

## 💡 Pro Tip

**Most datasets come with images scattered across train/val/test splits.**  
**Don't worry about this!** You'll reorganize them anyway, and `prepare_data.py` will create fresh train/val/test splits automatically.

---

## 🚨 Common Mistakes to Avoid

❌ **Don't:** Leave images in train/valid/test folders  
✅ **Do:** Organize by species first

❌ **Don't:** Download segmentation format  
✅ **Do:** Download classification format

❌ **Don't:** Worry about annotation files  
✅ **Do:** Focus on getting the images

---

## 📚 Still Confused?

**The Simplest Approach:**

1. Download **ANY format** that has images
2. Find the image files (.jpg, .png)
3. Organize them into species folders
4. That's it!

Our pipeline handles the rest automatically. The format doesn't matter as long as you can get the images organized by species!

---

**Ready?** Check the `DATASET_QUICK_START.md` for step-by-step download instructions! 🐟

