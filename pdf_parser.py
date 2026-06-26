import pypdf
import logging

def extract_text_from_pdf(pdf_file) -> str:
    """
    Extracts text from an uploaded PDF file object.
    """
    text = ""
    try:
        pdf_reader = pypdf.PdfReader(pdf_file)
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        if not text.strip():
            raise ValueError("The PDF appears to be empty or contains scannable images instead of selectable text.")
            
        return text
    except Exception as e:
        logging.error(f"Error reading PDF: {str(e)}")
        raise e