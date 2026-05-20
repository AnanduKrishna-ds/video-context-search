import cv2
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration

def frame_description(frames:list):

    processor = BlipProcessor.from_pretrained("models/blip")
    model = BlipForConditionalGeneration.from_pretrained("models/blip")

    for i in range(len(frames)):
        pil_image=Image.fromarray(cv2.cvtColor(frames[i]["frame"],cv2.COLOR_BGR2RGB))
        inputs = processor(pil_image, return_tensors="pt")
        output = model.generate(**inputs)
        caption = processor.decode(output[0], skip_special_tokens=True)
        frames[i]["caption"]=caption
    
    return frames


