# Drone Forest Fire Detection

![Computer Vision](https://img.shields.io/badge/Task-Computer%20Vision-blue.svg)
![Drone](https://img.shields.io/badge/Platform-Drone-green.svg)
![AI](https://img.shields.io/badge/Focus-Environment%20AI-orange.svg)

A deep learning-based system designed for the early detection of forest fires using aerial imagery from drones. This project leverages convolutional neural networks (CNNs) to analyze real-time video feeds and identify smoke or fire patterns in diverse environmental conditions.

## 🚀 Key Features

- **Fire Detection CNN Model**: Specialized architecture optimized for aerial perspectives and small fire hotspots.
- **Drone Image Preprocessing**: Automated pipeline for correcting motion blur, lens distortion, and environmental haze.
- **Dataset Training Pipeline**: Robust scripts for training models on public and custom forest fire datasets.
- **Real-time Detection Simulation**: A modular environment to simulate drone flight and fire detection on streaming data.

## 📂 Repository Structure

- `models/`: CNN architecture definitions and pre-trained weight utilities.
- `pipeline/`: Data ingestion, augmentation, and preprocessing scripts.
- `simulation/`: Mock environment for testing detection on video streams.
- `utils/`: Common geographic and visual processing helpers.

## 🛠️ Tech Stack

- **Frameworks**: PyTorch, TensorFlow
- **Visuals**: OpenCV, Matplotlib
- **Primary**: Python

## ⚙️ Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Simulation
```bash
python simulation/run_mock_flight.py --video data/forest_sample.mp4
```

---
*Developed by Navaneeth Krishna S | AI Engineer @ AMD*
