# 🐟 Fish Classification - Windows Quick Start

Welcome! Follow these steps to train your fish classification model on Windows.

## ⚡ Super Quick Start

**Just want to get started? Double-click this:**
```
docker-train.bat
```

That's it! The script will handle everything.

## 📋 Step-by-Step Guide

### 1. Prerequisites

Make sure you have:
- ✅ Docker Desktop installed: https://www.docker.com/products/docker-desktop
- ✅ Docker Desktop running (whale icon in system tray)

### 2. Choose Your Method

**Option A: Automated (Easiest)**
```cmd
docker-train.bat           # GPU version (faster)
docker-train-cpu.bat       # CPU version (works everywhere)
```

**Option B: Manual Control**
```cmd
docker-compose up --build
```

### 3. Monitor Progress

Open second Command Prompt:
```cmd
cd ml-training
docker-compose logs -f
```

### 4. Wait for Results

Training takes 15-60 minutes depending on your hardware.
Results will be in `models\` folder.

## 📚 More Help

- **Detailed Windows setup:** [WINDOWS_SETUP.md](WINDOWS_SETUP.md)
- **General Docker guide:** [DOCKER_SETUP.md](DOCKER_SETUP.md)
- **Quick reference:** [DOCKER_QUICK_REF.md](DOCKER_QUICK_REF.md)

## 🐛 Troubleshooting

**"docker is not recognized"**
→ Install Docker Desktop and restart Command Prompt

**"Cannot connect to Docker daemon"**
→ Open Docker Desktop and wait for it to start

**Training too slow**
→ Use GPU version: `docker-train.bat`
→ Or reduce batch_size in train.py

**Out of memory**
→ Reduce batch_size to 16 or 8 in train.py

See [WINDOWS_SETUP.md](WINDOWS_SETUP.md) for more solutions.

## 🎯 What's Next?

After training:
1. Check `models\confusion_matrix.png` for performance
2. Use trained model for predictions
3. Deploy as REST API (see main README)

Happy training! 🚀

