import requests
from io import BytesIO
from PIL import Image
import urllib.parse

from providers.base import ImageProviderBase


class PollinationsProvider(ImageProviderBase):
    def __init__(self, model="flux"):
        self.model = model
        self.base_url = "https://image.pollinations.ai/prompt"
    
    def generate(self, prompt: str, negative_prompt: str = "", n_images: int = 1, **kwargs):
        images = []
        
        # URL encode the prompt
        encoded_prompt = urllib.parse.quote(prompt)
        
        for i in range(n_images):
            # Add seed for variation between images
            seed = i * 42  # Different seed for each image
            url = f"{self.base_url}/{encoded_prompt}?width=1024&height=1024&seed={seed}&model={self.model}&nologo=true"
            
            print(f"🎨 Generating image {i+1}/{n_images} using {self.model}...")
            
            try:
                response = requests.get(url, timeout=60)
                
                if response.status_code != 200:
                    raise RuntimeError(f"Generation failed with status {response.status_code}")
                
                img = Image.open(BytesIO(response.content)).convert("RGB")
                images.append(img)
                print(f"✅ Generated image {i+1}/{n_images}")
                
            except Exception as e:
                raise RuntimeError(f"Failed to generate image: {str(e)}")
        
        return images