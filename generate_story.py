# generate_story.py
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch
import random

# -------------------------------
# BLIP Image Captioning
# -------------------------------
_blip_processor = None
_blip_model = None

def load_caption_model():
    global _blip_processor, _blip_model
    if _blip_processor is None or _blip_model is None:
        _blip_processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        _blip_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    return _blip_processor, _blip_model

def get_image_captions(images):
    processor, model = load_caption_model()
    captions = []
    for img in images:
        inputs = processor(images=img, return_tensors="pt")
        with torch.no_grad():
            output = model.generate(**inputs)
        caption = processor.decode(output[0], skip_special_tokens=True)
        captions.append(caption)
    return captions

# -------------------------------
# Advanced Template-based Story Generator
# -------------------------------
def generate_story_advanced(captions, style="adventurous"):
    """
    Generates a multi-paragraph story with varied connectors, emotions, and style.
    Fully offline, CPU-friendly.
    """
    story = f"This is a {style} story:\n\n"
    
    intro_phrases = ["Suddenly,", "Meanwhile,", "To everyone's surprise,", "Right after that,", "Unexpectedly,"]
    emotions = ["exciting", "amazing", "unexpected", "thrilling", "joyful", "dramatic"]

    paragraph = ""
    for i, cap in enumerate(captions, 1):
        intro = random.choice(intro_phrases)
        emotion = random.choice(emotions)
        paragraph += f"{intro} {cap}, which was truly {emotion}.\n"
        
        # Create a paragraph every 2 captions or at the end
        if i % 2 == 0 or i == len(captions):
            story += paragraph + "\n"
            paragraph = ""
    
    story += "And thus the day concluded, leaving everyone amazed!"
    return story
