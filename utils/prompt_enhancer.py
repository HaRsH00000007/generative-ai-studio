import pandas as pd


def enhance_prompt(base_prompt):
    """
    Generate three professional enhanced versions of a prompt:
    - Creative: Adds artistic direction, mood, and aesthetic refinement
    - Technical: Adds professional photography/rendering specifications
    - Marketing: Adds emotional appeal and aspirational luxury language
    
    Returns dict with three professionally enhanced options
    """
    
    # Analyze base prompt for context
    is_interior = any(word in base_prompt.lower() for word in ['interior', 'inside', 'room', 'lobby', 'penthouse'])
    is_exterior = any(word in base_prompt.lower() for word in ['exterior', 'villa', 'estate', 'facade', 'building'])
    is_aerial = any(word in base_prompt.lower() for word in ['aerial', 'drone', 'bird', 'overhead'])
    is_video = any(word in base_prompt.lower() for word in ['video', 'footage', 'motion', 'tour', 'walkthrough'])
    is_3d = any(word in base_prompt.lower() for word in ['3d', 'model', 'render', 'asset'])
    
    # === CREATIVE ENHANCEMENT ===
    creative_additions = []
    
    # Artistic direction
    creative_additions.append("award-winning composition")
    creative_additions.append("masterful use of light and shadow")
    creative_additions.append("stunning visual narrative")
    
    # Mood and atmosphere
    if is_interior:
        creative_additions.append("intimate yet spacious atmosphere")
        creative_additions.append("harmonious blend of textures and materials")
        creative_additions.append("sophisticated color palette with rich depth")
    elif is_exterior:
        creative_additions.append("dramatic interplay of natural and architectural elements")
        creative_additions.append("breathtaking sense of place and grandeur")
        creative_additions.append("perfectly balanced symmetry and organic flow")
    
    # Cinematic quality
    creative_additions.append("cinematic depth of field")
    creative_additions.append("gallery-quality artistic vision")
    creative_additions.append("evocative and immersive scene composition")
    
    if is_video:
        creative_additions.append("fluid and graceful camera movement")
        creative_additions.append("carefully choreographed visual storytelling")
    
    # Aesthetic refinement
    creative_additions.append("inspired by contemporary fine art photography")
    creative_additions.append("museum-worthy attention to aesthetic detail")
    
    creative = f"{base_prompt}, {', '.join(creative_additions)}"
    
    # === TECHNICAL ENHANCEMENT ===
    technical_additions = []
    
    # Camera specifications
    if not is_3d:
        if is_interior:
            technical_additions.append("shot with professional tilt-shift lens")
            technical_additions.append("16mm ultra-wide angle for spatial depth")
        elif is_aerial:
            technical_additions.append("captured with DJI Inspire 3 cinema drone")
            technical_additions.append("45-megapixel full-frame sensor")
        else:
            technical_additions.append("shot on medium format Hasselblad")
            technical_additions.append("85mm prime lens with shallow depth of field")
    
    # Rendering quality
    technical_additions.append("8K resolution with extreme detail clarity")
    technical_additions.append("professional color grading with perfect white balance")
    technical_additions.append("HDR tone mapping for maximum dynamic range")
    
    # Lighting specifications
    if is_interior:
        technical_additions.append("three-point lighting with softbox diffusion")
        technical_additions.append("natural window light balanced with architectural accent lighting")
    else:
        technical_additions.append("golden hour natural lighting with warm color temperature")
        technical_additions.append("professionally balanced exposure across highlights and shadows")
    
    # Post-processing
    technical_additions.append("razor-sharp focus with micro-contrast enhancement")
    technical_additions.append("photorealistic rendering with physical accuracy")
    
    if is_3d:
        technical_additions.append("PBR materials with accurate subsurface scattering")
        technical_additions.append("global illumination with ray-traced reflections")
        technical_additions.append("4K texture resolution with normal and displacement maps")
    else:
        technical_additions.append("zero lens distortion with perfect perspective correction")
        technical_additions.append("professional retouching maintaining natural authenticity")
    
    if is_video:
        technical_additions.append("60fps for ultra-smooth motion")
        technical_additions.append("LOG color profile for maximum post-production flexibility")
    
    technical = f"{base_prompt}, {', '.join(technical_additions)}"
    
    # === MARKETING ENHANCEMENT ===
    marketing_additions = []
    
    # Luxury positioning
    marketing_additions.append("epitome of sophisticated luxury living")
    marketing_additions.append("world-class architectural masterpiece")
    marketing_additions.append("prestigious and exclusive lifestyle statement")
    
    # Emotional appeal
    if is_interior:
        marketing_additions.append("sanctuary of refined elegance and comfort")
        marketing_additions.append("where timeless design meets contemporary opulence")
        marketing_additions.append("curated for the most discerning tastes")
    elif is_exterior:
        marketing_additions.append("commanding presence with breathtaking vistas")
        marketing_additions.append("architectural icon redefining luxury standards")
        marketing_additions.append("private paradise crafted for extraordinary living")
    
    # Aspirational language
    marketing_additions.append("investment-grade premium property")
    marketing_additions.append("uncompromising attention to every luxurious detail")
    marketing_additions.append("designed for those who demand perfection")
    
    # Brand positioning
    marketing_additions.append("featured in top-tier luxury lifestyle publications")
    marketing_additions.append("represents the pinnacle of high-end real estate")
    marketing_additions.append("coveted by global elite clientele")
    
    # Call to lifestyle
    marketing_additions.append("elevated living experience beyond compare")
    marketing_additions.append("transformative spaces that inspire and captivate")
    
    if is_video:
        marketing_additions.append("cinematic showcase of unparalleled luxury")
    
    marketing = f"{base_prompt}, {', '.join(marketing_additions)}"
    
    return {
        "🎨 Creative Enhancement": creative,
        "⚙️ Technical Enhancement": technical,
        "💎 Marketing Enhancement": marketing
    }


def load_excel_to_projects(file_path):
    """
    Load Excel file and extract project data.
    Expected columns: org_name, asset_type, prompt, description
    
    Returns list of dicts
    """
    try:
        df = pd.read_excel(file_path)
        
        # Convert to list of dicts
        projects = df.to_dict('records')
        
        return projects
    
    except Exception as e:
        raise ValueError(f"Error loading Excel: {str(e)}")
