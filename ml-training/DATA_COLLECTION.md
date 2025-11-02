# Fish Image Data Collection Guide

## Dataset Requirements

For a production-ready fish detection model, you need:

### Minimum Dataset
- **Per Species:** 100-200 images
- **Total Classes:** 4-10 species to start
- **Total Images:** 400-2000 images

### Recommended Dataset
- **Per Species:** 200-500 images
- **Total Classes:** 10-20 species
- **Total Images:** 2000-10000 images

## Data Quality Guidelines

### What Makes Good Training Images

✅ **DO:**
- Include clear, focused images of the fish
- Capture multiple angles (side view, top view)
- Vary lighting conditions (bright, dim, natural)
- Include different backgrounds (water, tank, boat)
- Use images of various sizes/ages of the same species
- Maintain consistent image resolution (minimum 224x224)

❌ **DON'T:**
- Include images with multiple fish (unless one is clearly primary)
- Use blurry or low-resolution images
- Include heavily edited or filtered images
- Mix different species in single images
- Use images where fish is partially cut off

### Image Diversity

For each species, aim for:

| Category | Examples | Why Important |
|----------|----------|---------------|
| **Angles** | Side, top, front, rear | Model learns all views |
| **Lighting** | Bright, dim, underwater, surface | Robust to real conditions |
| **Backgrounds** | Natural, artificial, varied | Prevents overfitting |
| **Fish Sizes** | Juvenile, adult, large | Scale-invariant features |
| **Conditions** | Alive, freshly caught, aquarium | Generalization |
| **Image Quality** | High-res, professional, amateur | Handles various sources |

## Public Datasets

### 1. Large Scale Fish Dataset
- **Source:** Research datasets
- **Size:** Thousands of images
- **Species:** Multiple common species
- **Format:** Organized by species
- **License:** Check individual dataset licenses

### 2. Fishial.AI Dataset
- **Source:** Open-source project (fishial.ai)
- **Size:** Large collection
- **Focus:** Fish species identification
- **Format:** Well-organized
- **License:** Open source

### 3. iNaturalist
- **Source:** iNaturalist platform
- **Content:** Community-submitted fish observations
- **Size:** Massive collection
- **Advantage:** Real-world, diverse conditions
- **Note:** May need filtering and quality checks

### 4. Kaggle Datasets
- Search for "fish species" or "fish classification"
- Multiple curated datasets available
- Easy download via Kaggle API

### 5. Custom Collection
- Your own photos
- Partner with fishermen, aquariums, marine researchers
- Stock photo databases
- Educational institution partnerships

## Data Collection Workflow

### Phase 1: Initial Collection (Days 1-3)
1. Identify 5-10 target species
2. Download from public datasets
3. Aim for 50-100 images per species
4. Organize into `data/raw/[species_name]/`

### Phase 2: Quality Control (Day 4)
1. Review all images
2. Remove duplicates
3. Delete low-quality images
4. Verify correct labeling

### Phase 3: Expansion (Days 5-7)
1. Identify species with low image counts
2. Seek additional sources
3. Collect more diverse examples
4. Target 100-200 images per species

### Phase 4: Refinement (Days 8-10)
1. Add challenging examples
2. Ensure diversity in conditions
3. Balance dataset across species
4. Final quality check

## Tools for Data Collection

### Image Download Tools
```bash
# Using Python + BeautifulSoup (custom script)
python scripts/download_images.py

# Using google-images-download
pip install google_images_download
googleimagesdownload --keywords "fish species bass" --limit 100

# Using flickr-scraper
pip install flickrapi
python scripts/scrape_flickr.py
```

### Image Processing Tools
```bash
# Batch resize images
mogrify -resize 224x224 -path output_dir input_dir/*.jpg

# Remove duplicates
pip install pillow
python scripts/remove_duplicates.py

# Quality filtering
python scripts/filter_quality.py --min-size 224
```

## Directory Structure

After collection, your data should look like:

```
data/
└── raw/
    ├── bass/
    │   ├── bass_001.jpg
    │   ├── bass_002.jpg
    │   └── ... (100+ images)
    ├── trout/
    │   ├── trout_001.jpg
    │   └── ... (100+ images)
    ├── salmon/
    │   └── ... (100+ images)
    └── [other_species]/
```

## Pre-Collection Checklist

- [ ] Define target species list
- [ ] Determine dataset size goals
- [ ] Identify data sources
- [ ] Set up directory structure
- [ ] Prepare storage space
- [ ] Review copyright/licenses
- [ ] Create naming convention

## Post-Collection Checklist

- [ ] Verify image counts per species
- [ ] Check for duplicates
- [ ] Validate image quality
- [ ] Ensure proper organization
- [ ] Balance dataset across species
- [ ] Backup original images
- [ ] Document data sources

## Legal Considerations

⚠️ **Important:**
- Respect copyright and licensing
- Use only publicly available or your own images
- Credit original sources where required
- For commercial use, ensure proper licensing
- Some datasets have specific terms of use

## Next Steps

After completing data collection:

1. **Prepare Data:** `python prepare_data.py`
2. **Train Model:** `python train.py`
3. **Evaluate:** Review confusion matrix
4. **Iterate:** Add more data if needed
5. **Deploy:** Integrate with Spring Boot app

## Getting Help

If you're struggling to collect enough data:
- Start with fewer species (4-5)
- Use more public datasets
- Accept lower accuracy initially
- Expand dataset over time
- Consider transfer learning advantages

Remember: With transfer learning, you can achieve good results with relatively small datasets compared to training from scratch!

