import os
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

# def derive_requirement_id(image_path: str) -> str:
#     screen = os.path.splitext(os.path.basename(image_path))[0]
#     return f"REQ-{screen.upper()}"


#import os

def derive_requirement_id(image_path: str) -> str:
    base = os.path.basename(image_path)
    name = os.path.splitext(base)[0]
    return f"REQ-{name.upper()}"

