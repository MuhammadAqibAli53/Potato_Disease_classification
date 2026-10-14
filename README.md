---
title: Potato Disease
emoji: 📚
colorFrom: gray
colorTo: red
sdk: gradio
sdk_version: 6.14.0
python_version: '3.13'
app_file: app.py
pinned: false
---

# Potato Leaf Disease Classification

A Gradio interface for classifying images of potato leaves with a saved TensorFlow/Keras model.

## Features
- Upload a potato leaf image
- Resize and normalize images to 256 × 256
- Run inference using `potatoes.h5`
- Predict **Early Blight**, **Late Blight**, or **Healthy**
- Display a model confidence percentage

## Tech stack
Python, TensorFlow/Keras, NumPy, Pillow, and Gradio.

## Run locally
Install the Python dependencies required by the project, place `potatoes.h5` beside `app.py`, then run:
```bash
python app.py
```

## Limitations
Predictions are estimates, not a substitute for expert agricultural diagnosis. Evaluation results and generalization to different field conditions are not established here.

## Maintainer
[Muhammad Aqib Ali](https://github.com/MuhammadAqibAli53)
