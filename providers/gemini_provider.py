# providers/gemini_provider.py
import os
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import base64

from providers.base import ImageProviderBase


class GeminiImagenProvider(ImageProviderBase):
    def __init__(self, model="imagen-4.0-generate-001"):
        """
        model: The Google Imagen model to use (default: imagen-4.0-generate-001)
        """
        self.model = model

        # The API key should be in your env variables
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise EnvironmentError("GOOGLE_API_KEY not found. Set it before running the app.")

        self.client = genai.Client(api_key=api_key)

    def generate(self, prompt: str, negative_prompt: str = "", n_images: int = 1, **kwargs):
        """
        Generates image(s) using Google Imagen.
        Returns list of PIL Image objects.
        """

        generation_config = types.GenerateImagesConfig(
            number_of_images=n_images
        )

        response = self.client.models.generate_images(
            model=self.model,
            prompt=prompt,
            config=generation_config
        )

        images = []
        for img in response.generated_images:
            if hasattr(img, "image"):
                try:
                    images.append(img.image)
                    continue
                except:
                    pass

            # fallback to decode
            data = None
            if hasattr(img, "b64_json"):
                data = base64.b64decode(img.b64_json)
            elif hasattr(img, "image_bytes"):
                data = img.image_bytes
            else:
                raise ValueError("Unexpected image format from Google GenAI response.")

            pil_img = Image.open(BytesIO(data)).convert("RGB")
            images.append(pil_img)

        return images
