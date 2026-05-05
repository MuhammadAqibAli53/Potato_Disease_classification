import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model(
    "potatoes.h5",
    compile=False   # 🔥 VERY IMPORTANT FIX
)
class_names = ['Early Blight', 'Late Blight', 'Healthy']

def classify_potato_leaf(image):
    # Convert to PIL Image if the input is a numpy array
    if isinstance(image, np.ndarray):
        image = Image.fromarray(image)
    
    # Preprocess the image
    img = image.resize((256, 256))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    # Run the model inference
    predictions = model.predict(img_array)
    predicted_class = class_names[np.argmax(predictions[0])]
    confidence = float(np.max(predictions[0]) * 100)
    
    return predicted_class, f"{confidence:.2f}%"

# Create the Gradio Interface (allow_flagging removed)
demo = gr.Interface(
    fn=classify_potato_leaf,
    inputs=gr.Image(type="pil", label="Upload Potato Leaf Image"),
    outputs=[
        gr.Textbox(label="Disease Classification"),
        gr.Textbox(label="Confidence Level")
    ],
    title="🥔 Potato Disease Classifier",
    description="Upload an image of a potato leaf to check whether it's Early Blight, Late Blight, or Healthy."
)

if __name__ == "__main__":
    demo.launch()