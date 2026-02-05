# Food Detection & Calorie Estimation (YOLOv8)

YOLOv8-based project to detect food items and estimate calories from images.

## Key Files
- `dataset/` – training & validation data  
- `train.py` – model training  
- `infer.py` – inference  
- `calorie.py` – calorie logic  
- `food.yaml` – dataset config  
- `run.sh` – helper script  

## Setup
```bash
pip install -r requirements.txt
```
## Usage
```bash
python train.py
python infer.py