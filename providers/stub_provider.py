from PIL import Image, ImageDraw, ImageFont
from typing import List
import io

from providers.base import ImageProviderBase, VideoProviderBase, Model3DProviderBase


class StubProvider(ImageProviderBase, VideoProviderBase, Model3DProviderBase):
    """
    Stub/Demo provider for testing UI without actual API calls.
    Generates placeholder images with text indicating what would be generated.
    """
    
    def __init__(self, name="stub"):
        self.name = name
    
    def generate(
        self,
        prompt: str,
        negative_prompt: str = "",
        n_images: int = 1,
        **kwargs
    ) -> List[Image.Image]:
        """
        Generate placeholder images for demo purposes.
        """
        images = []
        
        for i in range(n_images):
            # Create a placeholder image
            img = Image.new('RGB', (1024, 1024), color=(40, 40, 40))
            draw = ImageDraw.Draw(img)
            
            # Add text
            try:
                # Try to use a nice font
                font_large = ImageFont.truetype("arial.ttf", 40)
                font_small = ImageFont.truetype("arial.ttf", 24)
            except:
                # Fallback to default font
                font_large = ImageFont.load_default()
                font_small = ImageFont.load_default()
            
            # Draw provider name
            draw.text(
                (512, 300),
                f"DEMO MODE",
                fill=(255, 255, 255),
                font=font_large,
                anchor="mm"
            )
            
            draw.text(
                (512, 380),
                f"Provider: {self.name}",
                fill=(200, 200, 200),
                font=font_small,
                anchor="mm"
            )
            
            # Draw prompt (truncated)
            prompt_short = prompt[:60] + "..." if len(prompt) > 60 else prompt
            draw.text(
                (512, 450),
                f'"{prompt_short}"',
                fill=(150, 150, 255),
                font=font_small,
                anchor="mm"
            )
            
            # Draw image number
            draw.text(
                (512, 600),
                f"Image {i+1}/{n_images}",
                fill=(180, 180, 180),
                font=font_small,
                anchor="mm"
            )
            
            # Draw instruction
            draw.text(
                (512, 680),
                "Connect real API to generate actual content",
                fill=(100, 255, 100),
                font=font_small,
                anchor="mm"
            )
            
            images.append(img)
        
        return images
    
    def generate_video(
        self,
        prompt: str,
        duration: int = 10,
        fps: int = 30,
        **kwargs
    ) -> str:
        """
        Placeholder for video generation.
        In real implementation, this would call video generation APIs.
        """
        return f"demo_video_{self.name}.mp4"
    
    def generate_3d(
        self,
        prompt: str,
        export_format: str = "obj",
        **kwargs
    ) -> str:
        """
        Placeholder for 3D model generation.
        In real implementation, this would call 3D generation APIs.
        """
        return f"demo_model_{self.name}.{export_format}"