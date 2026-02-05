from PIL import Image
import pytesseract
# Added Certificate Details below till line 21
import requests
from urllib3.exceptions import InsecureRequestWarning

# Disable SSL warnings
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

# Patch requests.Session to ignore SSL globally
_old_request = requests.Session.request

def _request_no_ssl(self, *args, **kwargs):
    kwargs['verify'] = False  # disable SSL verification
    return _old_request(self, *args, **kwargs)

requests.Session.request = _request_no_ssl

def extract_text_from_image(image_path: str) -> str:
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text.strip()
