# Docker Quick Reference

## 🚀 Start Training (Choose One)

### GPU Training (Faster)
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

### CPU Training (Universal)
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

### Automated Script
**Linux/Mac:**
```bash
cd ml-training
./docker-train.sh
```

**Windows:**
```cmd
cd ml-training
docker-train.bat
REM Or CPU version:
docker-train-cpu.bat
```

## 📊 Monitor Training

```bash
# Watch logs in real-time
docker-compose logs -f

# Check if container is running
docker ps

# View resource usage
docker stats fish-classifier-training
```

## 🛑 Stop Training

```bash
# Graceful stop (Ctrl+C or):
docker-compose down

# Force stop
docker-compose kill
```

## 🔧 Common Commands

**Linux/Mac:**
```bash
# Rebuild after code changes
docker-compose build --no-cache

# Run interactive shell
docker-compose run --rm ml-training bash

# Run single command
docker-compose run --rm ml-training python3 prepare_data.py

# Check logs
docker-compose logs ml-training

# Clean everything
docker-compose down -v
docker system prune -a
```

**Windows:**
```cmd
REM Rebuild after code changes
docker-compose build --no-cache

REM Run interactive shell
docker-compose run --rm ml-training bash

REM Run single command
docker-compose run --rm ml-training python3 prepare_data.py

REM Check logs
docker-compose logs ml-training

REM Clean everything
docker-compose down -v
docker system prune -a
```

## 🐛 Troubleshooting

**Out of memory?**
- Reduce batch_size in train.py
- Use CPU version

**GPU not working?**
- Check NVIDIA drivers: nvidia-smi
- Install NVIDIA Container Toolkit

**Data not saving?**
- Verify volumes in docker-compose.yml
- Check permissions: ls -la models/

