import os
from pypdf import PdfWriter, PdfReader
from io import BytesIO

def merge_pdfs(files):
    """
    Merges a list of UploadedFile objects (from Streamlit).
    Returns a BytesIO object of the merged PDF.
    """
    merger = PdfWriter()
    try:
        for file in files:
            merger.append(file)
        
        output = BytesIO()
        merger.write(output)
        merger.close()
        output.seek(0)
        return output
    except Exception as e:
        raise ValueError(f"Error merging files: {str(e)}")

def split_pdf(file, page_range):
    """
    Splits a single PDF.
    page_range example: "1-5" or "1,3,5"
    Returns BytesIO object.
    """
    try:
        reader = PdfReader(file)
        writer = PdfWriter()
        
        # Simple parser for "1-3" format (1-based index to 0-based)
        if "-" in page_range:
            start, end = map(int, page_range.split("-"))
            pages = range(start - 1, end)
        else:
            # Comma separated or single page
            pages = [int(p.strip()) - 1 for p in page_range.split(",")]

        for p in pages:
            if 0 <= p < len(reader.pages):
                writer.add_page(reader.pages[p])
        
        output = BytesIO()
        writer.write(output)
        writer.close()
        output.seek(0)
        return output
    except Exception as e:
        raise ValueError(f"Error splitting file: {str(e)}")

def extract_metadata(file):
    """Returns basic stats: Page Count, Author, Creation Date"""
    reader = PdfReader(file)
    info = reader.metadata
    return {
        "filename": file.name,
        "pages": len(reader.pages),
        "author": info.get('/Author', 'Unknown'),
        "size_kb": round(file.size / 1024, 2)
    }