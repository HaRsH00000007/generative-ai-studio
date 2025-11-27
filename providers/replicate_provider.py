import replicate
import os
from PIL import Image
import requests
from io import BytesIO

from providers.base import ImageProviderBase


class ReplicateProvider(ImageProviderBase):
    def __init__(self, model="black-forest-labs/flux-schnell"):
        self.model = model
        self.api_token = os.getenv("REPLICATE_API_TOKEN")
        if not self.api_token:
            raise EnvironmentError("REPLICATE_API_TOKEN not found in environment variables.")
        
        # Set the API token
        os.environ["REPLICATE_API_TOKEN"] = self.api_token
        
        # Map model names to Replicate model versions
        self.model_map = {
            "black-forest-labs/flux-schnell": "black-forest-labs/flux-schnell",
            "flux-dev": "black-forest-labs/flux-dev",
            "stable-diffusion": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
            "sdxl": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b"
        }
        
        self.replicate_model = self.model_map.get(model, model)

    def generate(self, prompt: str, negative_prompt: str = "", n_images: int = 1, **kwargs):
        images = []
        
        print(f"🎨 Generating with Replicate: {self.replicate_model}")
        
        for i in range(n_images):
            try:
                # Run the model
                input_params = {
                    "prompt": prompt,
                    "num_outputs": 1,
                    "aspect_ratio": "1:1",
                    "output_format": "png",
                    "output_quality": 90,
                }
                
                # Add negative prompt if provided and supported
                if negative_prompt and "flux" not in self.replicate_model.lower():
                    input_params["negative_prompt"] = negative_prompt
                
                # Add guidance scale if provided
                if "guidance" in kwargs and "flux" not in self.replicate_model.lower():
                    input_params["guidance_scale"] = kwargs.get("guidance", 7.5)
                
                # Run the model
                output = replicate.run(
                    self.replicate_model,
                    input=input_params
                )
                
                # Output is a list of URLs
                if isinstance(output, list) and len(output) > 0:
                    image_url = output[0]
                else:
                    image_url = output
                
                # Download the image
                response = requests.get(image_url)
                img = Image.open(BytesIO(response.content)).convert("RGB")
                images.append(img)
                
                print(f"✅ Generated image {i+1}/{n_images}")
                
            except Exception as e:
                print(f"❌ Error generating image {i+1}: {e}")
                raise RuntimeError(f"Replicate generation failed: {e}")
        
        return images