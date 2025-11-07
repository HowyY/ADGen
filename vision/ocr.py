
import pytesseract, cv2
pytesseract.pytesseract.tesseract_cmd = r"d:\Program Files\Tesseract-OCR\tesseract.exe"

def read_text(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.bilateralFilter(gray, 9,75,75)
    txt = pytesseract.image_to_string(gray, lang='eng')
    txt = " ".join([t.strip() for t in txt.splitlines() if t.strip()])
    return txt
