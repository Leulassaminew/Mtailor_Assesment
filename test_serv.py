import os
import requests
import json

url = "https://api.cortex.cerebrium.ai/v4/p-bf38fce8/mtailor1/predict"
headers = {
  'Authorization': 'Bearer ' + os.environ["MTAILOR_AUTH_VALUE"]
}


#response = requests.request("GET", url, headers=headers)
#response = requests.post(url, headers=headers)
#print(response.text)
#print(response)



#files = [('file', open('images/n01440764_tench.jpeg', 'rb'))]

path = 'images/n01440764_tench.jpeg'
files = {'file': ('filename.jpg', open(path, 'rb'),'image/jpeg') }
response = requests.post(url, headers=headers, files=files)
print(response.text)
