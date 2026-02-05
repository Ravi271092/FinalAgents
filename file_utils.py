import os
import csv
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

def save_test_cases_csv(rows, image_path):
    base = os.path.splitext(os.path.basename(image_path))[0]
    path = f"outputs/test_cases/test_cases_{base}.csv"
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "TestCaseID", "RequirementID", "Title",
            "Preconditions", "Steps", "ExpectedResult", "Type"
        ])
        writer.writerows(rows)


def save_rtm_csv(rows, image_path):
    base = os.path.splitext(os.path.basename(image_path))[0]
    path = f"outputs/rtm/rtm_{base}.csv"
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "RequirementID", "TestCaseID", "CoverageType"
        ])
        writer.writerows(rows)

def get_image_files(folder):
    return [
        os.path.join(folder, f)
        for f in os.listdir(folder)
        if f.lower().endswith((".png", ".jpg", ".jpeg"))
    ]
