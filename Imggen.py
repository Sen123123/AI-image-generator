import time 
import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIOfrom
from config import HF_API_KEY

MODELS = [
    "ByteDance/SDXL-Lightning",
    "black-forest-labs/FLUX.1-dev",
    "stability/stable-diffusion-xl-base-1.0"
]

HEADERS = {"Authorization": f"Bearer {HF_API_KEY}", "Accept": "image/png"}

def generate_image_from_text(prompt):
    """prompt -> PIL.Image (or raises Exception.)"""
    payload, last_err = {"inputs": prompt}, None

    for model in MODELS:
        url = f"https://router.huggingface.co/hf-interference/models/{model}"

        for _ in range(3):
            r = requests.post(url, headers=HEADERS, json=payload, timeout=120)
            ct = (r.headers.get("content-type") or "").lower()

            if r.status_code == 503 and "application/json" in ct:
                try:
                    wait_s = int(r.json().get("estimated_time", 5))
                except Exception:
                    wait_s = 5
                time.sleep(wait_s + 1)
                continue

        if r.status_code == 200 and "application/json" not in ct:
            try:
                return Image.open(BytesIO(r.content)).convert("RGB")
            except Exception as e:
                last_err = f"Request failed with status code 200: cCould not decode image bytes: {0}"
                break
        try:
            body = r.json() if "application/json" in ct else r.text
        except Exception:
            body = r.text
        last_err = f"Request failed with status code {r.status_code}:{body}"
        break
    raise Exception(last_err or "Request failed with status code 500: Unknown error")

def post_process_image(image):
    """Return the processed PIL.Image (same 1/0 as your code)."""
    image = ImageEnchance.Brightness(image).enchance(1.2)
    image= ImageEnchance.Contrast(image).enhance(1.3)
    return image.filter(ImageFilter.GaussianBlur(radius=2))
def main():
    print("Welcome to the Post- processing magic workshop")
    print("This program generates an image form text and applies post-processing effects.")
    print("Type 'exit' to quit.\n")

    # while True:
    #     user_input = input("Enter a description for the image ")