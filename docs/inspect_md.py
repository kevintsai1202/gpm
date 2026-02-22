import os
from markitdown import MarkItDown

def main():
    print(dir(MarkItDown))
    import inspect
    print(inspect.signature(MarkItDown))
    
    # Just to check what properties exist on the result
    md = MarkItDown()
    src_dir = r"e:\github\gpm\docs"
    pptx_path = os.path.join(src_dir, "蟲洞GPM  Training Guide-Session 1.pptx")
    result = md.convert(pptx_path)
    print("Result attributes:", dir(result))

if __name__ == "__main__":
    main()
