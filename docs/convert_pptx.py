import os
from markitdown import MarkItDown

def main():
    md = MarkItDown()
    src_dir = r"e:\github\gpm\docs"
    
    for i in range(1, 8):
        filename = f"蟲洞GPM  Training Guide-Session {i}"
        pptx_path = os.path.join(src_dir, f"{filename}.pptx")
        md_path = os.path.join(src_dir, f"{filename}.md")
        
        if os.path.exists(pptx_path):
            print(f"Converting {filename}.pptx...")
            try:
                result = md.convert(pptx_path)
                with open(md_path, "w", encoding="utf-8") as f:
                    f.write(result.text_content)
                print(f"Success: {filename}.md")
            except Exception as e:
                print(f"Failed {filename}: {str(e)}")
        else:
            print(f"File not found: {pptx_path}")

if __name__ == "__main__":
    main()
