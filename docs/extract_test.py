from pptx import Presentation

pptx_path = r"e:\github\gpm\docs\蟲洞GPM  Training Guide-Session 1.pptx"
prs = Presentation(pptx_path)

for i, slide in enumerate(prs.slides):
    if i >= 4:
        break
    print(f"Slide {i+1}")
    for shape in slide.shapes:
        print(f" - {shape.name}: type={shape.shape_type}")
        if shape.shape_type == 13: # msoPicture
            print(f"   Image size: {len(shape.image.blob)} bytes, ext: {shape.image.ext}")
