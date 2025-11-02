# Fish Image Dataset

## Directory Structure

Organize your fish images in the following structure:

```
data/
├── raw/                    # Original fish images
│   ├── bass/              # Bass species images
│   ├── trout/             # Trout species images
│   ├── salmon/            # Salmon species images
│   └── [other_species]/   # Add more species as needed
└── processed/             # Preprocessed images (auto-generated)
    ├── train/             # Training split
    ├── validation/        # Validation split
    └── test/              # Test split
```

## Adding Images

1. Create a folder for each species in `raw/`
2. Add at least 100-200 images per species for good results
3. Images can be in JPG, PNG, or JPEG format
4. Aim for diverse angles, lighting, and backgrounds

## Recommended Resources

- Large Scale Fish Dataset
- Fishial.AI open-source project
- Custom collected images

## Data Quality Guidelines

- Use clear, focused images of the fish
- Include images at various angles (side, top, etc.)
- Vary lighting conditions
- Remove duplicates and low-quality images

