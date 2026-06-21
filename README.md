# Parking Lot Detection Using Deep Learning

Binary parking-space occupancy detection using multiple deep learning architectures on the PKLot dataset.

## Overview

This project implements and evaluates multiple CNN-based models for detecting whether individual parking spaces are occupied or empty. The models are trained and evaluated on the PKLot dataset.

## Models Implemented

| Model | Description |
|-------|-------------|
| **Custom CNN** | Baseline convolutional neural network |
| **SE-CNN** | CNN with Squeeze-and-Excitation attention blocks |
| **VGG16** | Transfer learning with pretrained VGG16 backbone |
| **Vision Transformer (ViT)** | Transformer-based image classification |

## Dataset

- **PKLot Dataset** — Benchmark dataset for parking lot occupancy detection
- Binary classification: Occupied vs. Empty parking spaces

## Results

All models achieve strong performance on the binary classification task. See the merged notebook for detailed comparison metrics and confusion matrices.

## Files

- `PK_Lot_Merged_Final.ipynb` — Complete merged notebook with all models and results
- `Individual_Ahmed_Hany.ipynb` — Individual experimentation notebook
- `analyze_ahmed.py` — Analysis helper script

## Tech Stack

Python, TensorFlow/Keras, PyTorch, CNNs, VGG16, Vision Transformer (ViT)

## Course

Deep Learning — The British University in Egypt
