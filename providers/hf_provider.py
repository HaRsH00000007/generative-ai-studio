import requests
from io import BytesIO
from PIL import Image
import os
import time

from providers.base import ImageProviderBase


class HuggingFaceProvider(ImageProviderBase):
    def __init__(self, model="stabilityai/stable-diffusion-2-1"):
        self.model = model
        self.api_key = os.getenv("HF_API_KEY")
        if not self.api_key:
            raise EnvironmentError("HF_API_KEY not found in environment variables.")

        self.api_url = f"https://api-inference.huggingface.co/models/{self.model}"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
        }

    def generate(self, prompt: str, negative_prompt: str = "", n_images: int = 1, **kwargs):
        images = []

        payload = {"inputs": prompt}
        
        # Add negative prompt if supported
        if negative_prompt:
            payload["negative_prompt"] = negative_prompt

        for i in range(n_images):
            response = requests.post(
                self.api_url, 
                headers=self.headers, 
                json=payload
            )

            # Model loading - wait and retry
            if response.status_code == 503:
                print("⏳ Model loading, waiting 20 seconds...")
                time.sleep(20)
                response = requests.post(
                    self.api_url, 
                    headers=self.headers, 
                    json=payload
                )

            if response.status_code != 200:
                raise RuntimeError(f"API Error {response.status_code}: {response.text}")

            # Convert bytes to image
            img = Image.open(BytesIO(response.content)).convert("RGB")
            images.append(img)
            
            print(f"✅ Generated image {i+1}/{n_images}")

        return images