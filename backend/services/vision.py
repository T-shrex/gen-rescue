from openai import OpenAI
from PIL import Image
from config import VISION_MODEL, OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def analyze_image(file):
    image = Image.open(file.file)

    try:
        response = client.responses.create(
            model=VISION_MODEL,
            input=[{
                "role": "user",
                "content": [
                    {"type": "input_text", "text": "Detect hazards or dangerous situations in this image."}
                ]
            }]
        )
        return getattr(response, "output_text", str(response))
    except Exception:
        return {"format": image.format, "size": image.size}
