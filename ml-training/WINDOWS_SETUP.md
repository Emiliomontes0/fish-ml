# Windows Setup Guide

Quick start guide for running the fish classification training on Windows.

## Prerequisites

1. **Install Docker Desktop for Windows**
   - Download: https://www.docker.com/products/docker-desktop
   - After installation, make sure Docker Desktop is running
   - Enable WSL2 backend (Settings → General → Use the WSL 2 based engine)

2. **GPU Support (Optional)**
   - NVIDIA GPU with drivers installed
   - Docker Desktop will automatically detect GPU

## Quick Start

### Method 1: Double-click Scripts (Easiest!)

1. Open File Explorer and navigate to `ml-training` folder
2. Double-click:
   - `docker-train.bat` for GPU training
   - `docker-train-cpu.bat` for CPU training

### Method 2: Command Line

Open **Command Prompt** or **PowerShell**:

```cmd
cd C:\Users\YourName\Desktop\projects\SpringBoot\ml-training

REM Option 1: GPU Training
docker-train.bat

REM Option 2: CPU Training (if no GPU)
docker-train-cpu.bat

REM Option 3: Manual control
docker-compose up --build
```

## First Time Setup

### 1. Consolidate Data (if not done already)

Open PowerShell in `ml-training` directory:

```powershell
python consolidate_species.py
```

### 2. Build Docker Image

```cmd
docker-compose build
```

### 3. Train Model

```cmd
REM Clean old data first
rmdir /s /q data\processed
mkdir data\processed

REM Prepare data
docker-compose run --rm ml-training python3 prepare_data.py

REM Train
docker-compose up ml-training
```

## Monitoring Training

### Watch Logs

Open a second Command Prompt:

```cmd
cd ml-training
docker-compose logs -f
```

### Check Container Status

```cmd
docker ps
docker stats fish-classifier-training
```

## Troubleshooting

### "docker is not recognized"
- Make sure Docker Desktop is installed and running
- Restart Command Prompt after installing Docker

### "Build failed"
- Check internet connection (needs to download base images)
- Try: `docker-compose build --no-cache`

### "Cannot connect to Docker daemon"
- Open Docker Desktop application
- Wait for it to fully start (whale icon in system tray)
- Restart Docker Desktop if stuck

### "Permission denied" or "Access denied"
- Run Command Prompt as Administrator (Right-click → Run as administrator)
- Or grant yourself permissions to `data/` and `models/` folders

### GPU Not Working

Check if NVIDIA GPU is detected:

```cmd
nvidia-smi
```

If no output, install NVIDIA drivers:
- https://www.nvidia.com/drivers

If drivers installed but still not working:
1. Docker Desktop → Settings → Resources → WSL Integration
2. Enable integration with your WSL distro
3. Restart Docker Desktop

### Out of Memory

Reduce batch size in `train.py`:

Open `ml-training/train.py`, change line 23:
```python
def __init__(self, data_dir='data/processed', model_dir='models', 
             img_size=(224, 224), batch_size=16, epochs=50):  # Changed from 32 to 16
```

Then rebuild:
```cmd
docker-compose build
docker-compose up ml-training
```

### WSL2 Issues

Update WSL2:
```powershell
# Run PowerShell as Administrator
wsl --update
wsl --shutdown
# Restart Docker Desktop
```

### Path Issues

If you see path-related errors:
- Make sure you're in the correct directory: `cd ml-training`
- Use forward slashes in Docker commands: `/app/data` not `\app\data`

### Slow Performance

- Use GPU version if available: `docker-train.bat`
- If on CPU: reduce batch_size (see above)
- Close other heavy applications

## Network Drive Issues

If project is on a network drive or OneDrive:
1. Move project to local drive (C:\Users\YourName\Desktop\)
2. Or add drive in Docker Desktop → Settings → Resources → Shared Drives

## Next Steps

After training completes:
- Check `models\` folder for:
  - `best_model.h5` - trained model
  - `confusion_matrix.png` - performance metrics
  - `training_history.png` - training progress
  - `classification_report.txt` - detailed stats

## Getting Help

Check logs:
```cmd
docker-compose logs ml-training > training.log
type training.log
```

Clean start:
```cmd
docker-compose down
docker-compose build --no-cache
docker-compose up
```

## Windows-Specific Tips

1. **Use PowerShell** for better terminal experience
2. **Keep Docker Desktop running** in background
3. **Antivirus** might slow down Docker - add exceptions if needed
4. **Windows Defender** - add Docker and project folders to exclusions
5. **Virtualization** - Enable Hyper-V or Virtualization in BIOS if disabled

