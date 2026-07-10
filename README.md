# yolo-astronomical-finetuning

Fine-tuning YOLOv8 to detect galaxies in astronomical imagery using the Galaxy Zoo dataset.

## Project Structure

configs/    # YAML configs for dataset and training
data/       # raw, interim, and processed data (gitignored)
notebooks/  # exploratory analysis and results
src/        # importable Python package
scripts/    # CLI entry points
tests/      # unit tests
runs/       # training outputs (gitignored)
assets/     # README images and sample predictions

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
# Download dataset
python scripts/download_data.py

# Convert labels to YOLO format
python scripts/prepare_dataset.py

# Train
python scripts/train.py --config configs/train_config.yaml

# Predict
python scripts/predict.py --image path/to/image.jpg
```

## Environment
- Local development: macOS, Python 3.9+
- Training: NVIDIA RTX 6000 Ada (UC Merced JupyterHub)

## Results
*To be added after training.*

