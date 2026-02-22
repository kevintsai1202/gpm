import os
import re
from pptx import Presentation

def sanitize_name(name):
    return name.replace(' ', '').replace(';', '')

def extract_and_fix():
    src_dir = r"e:\github\gpm\docs"
    img_dir = os.path.join(src_dir, "images")
    if not os.path.exists(img_dir):
        os.makedirs(img_dir)
        
    for i in range(1, 8):
        filename = f"蟲洞GPM  Training Guide-Session {i}"
        pptx_path = os.path.join(src_dir, f"{filename}.pptx")
        md_path = os.path.join(src_dir, f"{filename}.md")
        
        if not os.path.exists(pptx_path) or not os.path.exists(md_path):
            continue
            
        print(f"Processing {filename}...")
        prs = Presentation(pptx_path)
        
        # Keep track of renamed images
        image_map = {} # sanitized_base -> new_filename
        
        for slide in prs.slides:
            for shape in slide.shapes:
                if shape.shape_type == 13: # msoPicture
                    sanitized = sanitize_name(shape.name)
                    ext = shape.image.ext
                    if not ext:
                        ext = "jpg"
                    img_filename = f"{sanitized}.{ext}"
                    img_path = os.path.join(img_dir, img_filename)
                    
                    try:
                        with open(img_path, "wb") as f:
                            f.write(shape.image.blob)
                        image_map[sanitized] = f"images/{img_filename}"
                    except Exception as e:
                        print(f"Failed to save {img_filename}: {e}")
        
        # Fix markdown
        with open(md_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Replace occurrences like GoogleShape93p4.jpg with images/GoogleShape93p4.png
        for sanitized, new_img_path in image_map.items():
            # MarkItDown seems to add .jpg or .png, we use regex to catch both
            pattern = re.compile(re.escape(sanitized) + r'\.[a-zA-Z]+')
            content = pattern.sub(new_img_path, content)
            
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(content)
            
        print(f"Done processing {filename}. Extracted {len(image_map)} images.")

if __name__ == "__main__":
    extract_and_fix()
