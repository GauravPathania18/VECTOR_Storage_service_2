import requests

API_KEY = "AIzaSyAGMP8iTkV9-0QGJwGXyfVFCCYM9WM-ak4"
CX = "1314dfbd4662245d8"

url = "https://www.googleapis.com/customsearch/v1"
params = {"key": API_KEY, "cx": CX, "q": "ChatGPT latest news"}
resp = requests.get(url, params=params)
print(resp.json())
