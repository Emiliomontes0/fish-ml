@echo off
REM Quick training script for Docker CPU on Windows

echo ========================================
echo Fish Classification Docker Training (CPU)
echo ========================================
echo.

REM Step 1: Consolidate species if needed
echo Step 1: Checking data consolidation...
if not exist "data\raw\grouper\.consolidated" (
    echo Running consolidation...
    python consolidate_species.py
    echo. > data\raw\.consolidated
) else (
    echo Data already consolidated
)

REM Step 2: Clean old processed data
echo.
echo Step 2: Cleaning old processed data...
if exist "data\processed" (
    rmdir /s /q data\processed
)
mkdir data\processed

REM Step 3: Prepare data
echo.
echo Step 3: Preparing data with Docker...
docker-compose -f docker-compose.cpu.yml run --rm ml-training python3 prepare_data.py

REM Step 4: Train model
echo.
echo Step 4: Starting training...
echo This may take a while. You can monitor progress with: docker-compose logs -f
docker-compose -f docker-compose.cpu.yml up ml-training

echo.
echo ========================================
echo Training Complete!
echo Check models\ directory for results
echo ========================================

pause

