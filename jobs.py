import json
import urllib.request
from pathlib import Path

CONFIG = json.loads((Path(__file__).parent / "config.json").read_text())
PRINTER_URL = CONFIG["api"] + "/v1/jobs"


def list_jobs():
    headers = {
        "Authorization": "Basic cHJpbnRlcjo0WjNPYzBNbDlxV1VtRnlGUDJlNUZqaWY=",
        "x-api-key": "c4ca0247ad018d24a01eeaf764087cae226a2127",
    }
    return json.load(urllib.request.urlopen(urllib.request.Request(PRINTER_URL, headers=headers)))


if __name__ == "__main__":
    for job in list_jobs():
        print(job["id"], job["file"])
