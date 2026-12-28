import os
import requests
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--image", type=str, required=True)
parser.add_argument("--url", type=str, required=True)
args = parser.parse_args()

headers = {
  'Authorization': 'Bearer ' + os.environ["MTAILOR_AUTH_VALUE"]
}

files = {'file': ('filename.jpg', open(args.image, 'rb'),'image/jpeg') }
response = requests.post(f"{args.url}/predict", headers=headers, files=files)
print(response.text)
print(response)