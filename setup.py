import os
import urllib.request
import zipfile

URL = "https://github.com/XTLS/Xray-core/releases/latest/download/Xray-linux-64.zip"
ZIP = "/tmp/xray.zip"

print("Downloading Xray-core ...")
req = urllib.request.Request(URL, headers={"User-Agent": "sg-node-setup"})
with urllib.request.urlopen(req, timeout=120) as resp, open(ZIP, "wb") as f:
    f.write(resp.read())

print("Extracting ...")
with zipfile.ZipFile(ZIP) as z:
    z.extractall(".")

os.chmod("./xray", 0o755)
print("xray ready:", os.path.exists("./xray"))
