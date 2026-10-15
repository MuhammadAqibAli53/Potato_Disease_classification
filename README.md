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

# Potato Leaf Disease Classifier
### Computer Vision · TensorFlow · Model Deployment

An image-classification application that demonstrates how a saved deep learning model can be wrapped in an accessible Gradio prediction interface.

**Skills showcased:** Python · TensorFlow/Keras · Image Preprocessing · Model Inference · Gradio · AI Application Integration

## The task
Classify a photograph of a potato leaf into one of three classes:
**Early Blight**, **Late Blight**, or **Healthy**.

## Inference architecture
```text
Uploaded leaf image
       |
Convert to PIL (if required)
       |
Resize image to 256 x 256
       |
Normalize pixels to [0, 1]
       |
Add batch dimension
       |
TensorFlow / Keras model (potatoes.h5)
       |
Argmax class + max prediction score
       |
Gradio prediction and confidence display
```

## Engineering decisions
| Decision | Why it matters |
|---|---|
| Fixed input resolution | Matches the expected model input |
| Pixel normalization | Consistent preprocessing for inference |
| Explicit class-name mapping | Converts numeric predictions into readable labels |
| Separate classification function | Decouples model inference from UI presentation |
| Gradio interface | Allows testing from a browser without a custom front end |

## Stack
Python, TensorFlow/Keras, NumPy, Pillow, Gradio.

## Local use
Ensure the trained `potatoes.h5` model and required dependencies are installed. Then run `python app.py`.

## Limitations
The displayed confidence is a model score, not a calibrated probability. Performance on real-world field images has not been independently validated here.

**Maintained by [Muhammad Aqib Ali](https://github.com/MuhammadAqibAli53).**
