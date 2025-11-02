# Docker Setup Guide for Fish Classification Training

This guide helps you run the ML training pipeline in a Docker container on your desktop, which can handle intensive computations better.

> **Windows users:** Also check [WINDOWS_SETUP.md](WINDOWS_SETUP.md) for Windows-specific instructions and troubleshooting.

## Prerequisites

1. **Docker Desktop** installed:
   - [Download for Mac](https://www.docker.com/products/docker-desktop)
   - [Download for Windows](https://www.docker.com/products/docker-desktop)
   - [Download for Linux](https://docs.docker.com/engine/install/)

2. **GPU Support (Optional but Recommended for Faster Training)**:
   - NVIDIA GPU with CUDA support
   - [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html)

## Quick Start

### Option A: GPU Training (Faster) ⚡

**Linux/Mac:**
```bash
cd ml-training
docker-compose up --build
```

**Windows:**
```cmd
cd ml-training
docker-compose up --build
```

### Option B: CPU Training (Works Everywhere) 💻

**Linux/Mac:**
```bash
cd ml-training
docker-compose -f docker-compose.cpu.yml up --build
```

**Windows:**
```cmd
cd ml-training
docker-compose -f docker-compose.cpu.yml up --build
```

### Option C: Automated Script 🚀

**Linux/Mac:**
```bash
cd ml-training
./docker-train.sh
```

**Windows:**
```cmd
cd ml-training
docker-train.bat
REM Or for CPU version:
docker-train-cpu.bat
```

This will:
- Build the Docker image with all dependencies
- Consolidate data if needed
- Prepare the data splits
- Start training automatically
- Mount data and models directories so they persist outside the container

### 2. Run Individual Commands

If you want to run specific commands (like preparing data first):

```bash
# Build the image
cd ml-training
docker build -t fish-classifier .

# Prepare data (Linux/Mac)
docker run --rm -v $(pwd)/data:/app/data -v $(pwd)/models:/app/models fish-classifier python3 prepare_data.py

# Train the model (Linux/Mac)
docker run --rm -v $(pwd)/data:/app/data -v $(pwd)/models:/app/models fish-classifier python3 train.py
```

**Windows:** Replace `$(pwd)` with `%cd%`:
```cmd
docker run --rm -v %cd%\data:/app/data -v %cd%\models:/app/models fish-classifier python3 prepare_data.py
docker run --rm -v %cd%\data:/app/data -v %cd%\models:/app/models fish-classifier python3 train.py
```

### 3. Interactive Shell

To run commands interactively:

```bash
docker-compose run --rm ml-training bash

# Then inside the container:
python3 prepare_data.py
python3 train.py
```

## GPU Support

If you have an NVIDIA GPU, uncomment the GPU section in `docker-compose.yml`:

```yaml
deploy:
  resources:
    reservations:
      devices:
        - driver: nvidia
          count: all
          capabilities: [gpu]
```

Then rebuild:
```bash
docker-compose down
docker-compose up --build
```

Verify GPU is working:
```bash
docker-compose run --rm ml-training python3 -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

## Data Organization

Your directory structure should be:

```
ml-training/
├── data/
│   ├── raw/           # Original images by species
│   │   ├── grouper/
│   │   ├── jack/
│   │   └── ...
│   ├── processed/     # Preprocessed train/val/test splits
│   └── images/        # Roboflow dataset (if you have it)
├── models/            # Trained models saved here
├── Dockerfile
└── docker-compose.yml
```

## Complete Training Workflow

```bash
# 1. Make sure your data is consolidated
cd ml-training
python3 consolidate_species.py

# 2. Build Docker image
docker-compose build

# 3. Prepare data (remove old processed data first)
docker-compose run --rm ml-training rm -rf data/processed
docker-compose run --rm ml-training python3 prepare_data.py

# 4. Train model
docker-compose up ml-training
```

Or all in one go:
```bash
docker-compose run --rm ml-training bash -c "rm -rf data/processed && python3 prepare_data.py && python3 train.py"
```

## Monitoring Training

View logs in real-time:
```bash
docker-compose logs -f ml-training
```

Stop training gracefully (Ctrl+C):
```bash
docker-compose down
```

## Troubleshooting

### Out of Memory Errors
- Reduce `batch_size` in `train.py` (line 23)
- Use CPU instead of GPU (comment out GPU section in docker-compose.yml)

### Permission Errors
On Linux/Mac:
```bash
sudo chown -R $USER:$USER data/ models/
```

On Windows:
- Right-click `data/` and `models/` folders → Properties → Security → Edit permissions

### Windows-Specific Issues

**Path Issues:**
- Docker Desktop on Windows uses Linux containers by default
- Always use forward slashes `/` in docker-compose volumes
- Use `%cd%` instead of `$(pwd)` in Command Prompt

**WSL2:**
- Docker Desktop on Windows uses WSL2 backend
- Make sure WSL2 is properly installed and updated
- Use `wsl --update` in PowerShell (as admin)

**Drive Access:**
- If your project is on a network drive, you may need to add it in Docker Desktop settings:
  - Docker Desktop → Settings → Resources → Shared Drives

### GPU Not Detected
1. Check NVIDIA drivers: `nvidia-smi`
2. Install NVIDIA Container Toolkit
3. Restart Docker Desktop

### Data Not Persisting
Make sure volumes are mounted in `docker-compose.yml`:
```yaml
volumes:
  - ./data:/app/data
  - ./models:/app/models
```

## Next Steps

After training completes:
1. Models saved in `models/` directory
2. View confusion matrix: `models/confusion_matrix.png`
3. Training history: `models/training_history.png`
4. Use the trained model for predictions

## Production Deployment

For deploying the trained model as an API, create a separate Dockerfile for inference:

```dockerfile
FROM tensorflow/tensorflow:2.15.0
# ... API setup
```

See the main project README for API deployment instructions.

