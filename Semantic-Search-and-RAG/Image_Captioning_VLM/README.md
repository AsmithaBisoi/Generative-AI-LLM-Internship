# Image Captioning using BLIP

## Project Overview
This project implements an image captioning pipeline using the BLIP (Bootstrapping Language-Image Pre-training) vision-language model.

## Model Used
- Model: Salesforce BLIP Image Captioning Base
- Library: Hugging Face Transformers
- Framework: PyTorch
- Environment: Google Colab
- Hardware: NVIDIA T4 GPU

## Workflow
1. Load the pretrained BLIP processor and model.
2. Upload an image.
3. Convert the image into RGB format.
4. Process the image using the BLIP processor.
5. Generate a caption using the model.
6. Display the uploaded image and generated caption.

## Sample Test
- Input: Flower wallpaper with a black background.
- Generated Caption: "pink flowers on a black background"

## Files
- `Image_Captioning_VLM.ipynb` — Complete implementation and execution.

## Result
The model successfully generated a descriptive caption for the uploaded image.