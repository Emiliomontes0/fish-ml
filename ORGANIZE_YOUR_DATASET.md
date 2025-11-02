# Organizing Your Downloaded Dataset

Your dataset is downloaded but needs to be organized! Here's how.

## 🎯 What You Have Now

After extracting your dataset, you probably have:
```
downloaded_dataset/
├── train/
│   ├── _annotations.coco.json
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ...
├── valid/
│   ├── _annotations.coco.json
│   └── ...
└── test/
    ├── _annotations.coco.json
    └── ...
```

## ✅ What We Need

Our training script needs images organized **by species**:
```
ml-training/data/raw/
├── species1/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ...
├── species2/
│   └── ...
```

## 🚀 Automatic Organization (Recommended)

I've created a script to do this automatically! 

### Step 1: Find Your Extracted Dataset

What's the path to your extracted folder? It might be:
- `~/Downloads/fish-dataset`
- `./fish-1` 
- Or wherever you extracted it

### Step 2: Run the Organizer Script

```bash
cd ml-training

# Run the organizer (replace with your actual path)
python organize_roboflow.py /path/to/your/extracted/dataset
```

**Example:**
```bash
# If you downloaded to Downloads folder
python organize_roboflow.py ~/Downloads/fish-1

# If it's in the current directory
python organize_roboflow.py .
```

### Step 3: Verify It Worked

The script will show you:
- How many species it found
- How many images per species
- Where the images were organized

### Step 4: Continue Training

```bash
python prepare_data.py
python train.py
```

---

## 🔧 Manual Organization (Alternative)

If the automatic script doesn't work, you can organize manually:

### Option 1: Check the annotation files

1. Open `train/_annotations.coco.json` in a text editor
2. Look for the `categories` section
3. Note the species names
4. Create folders for each species
5. Copy images into the appropriate species folders

### Option 2: Use a simpler approach

1. Look at the image filenames - they might indicate species
2. Look for any README or documentation in the dataset
3. Manually create species folders and move images

---

## ❓ Troubleshooting

### "No annotation files found"

If you get this error:
- Your dataset might be in a different format
- Try looking for other JSON or text files
- Check if there's a README in the dataset

### "Directory not found"

Make sure you're providing the correct path:
```bash
# Check if the path exists
ls /path/to/your/dataset

# Use absolute or relative paths
python organize_roboflow.py ./dataset-name
```

### Need to see what's in your dataset?

```bash
# List contents
ls -la /path/to/your/dataset

# Look for annotation files
find /path/to/your/dataset -name "*.json" -o -name "*.txt"
```

---

## 💡 Quick Reference

**The workflow is:**
1. ✅ Download dataset
2. ✅ Extract it
3. **🔄 Organize by species** ← You are here!
4. ⏭️ Prepare data
5. ⏭️ Train model

---

## 🎉 After Organization

Once organized, your `ml-training/data/raw/` should have:

```
ml-training/data/raw/
├── species1/
│   ├── img1.jpg
│   └── img2.jpg
├── species2/
│   └── ...
```

Then just run:
```bash
python prepare_data.py
python train.py
```

---

## Need Help?

**What's the path to your extracted dataset?** I can help you run the organization script!

Just tell me:
1. Where you downloaded/extracted the dataset
2. Or paste the output of `ls` from that directory

