import cv2
import easyocr


class OCRReader:
    def __init__(self, languages=("en",)):
        self.reader = easyocr.Reader(list(languages), gpu=False)

    def read_text(self, frame):
        # Basic preprocessing to improve legibility
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        results = self.reader.readtext(gray, detail=0)
        cleaned_text = " ".join(results).strip()
        return cleaned_text
