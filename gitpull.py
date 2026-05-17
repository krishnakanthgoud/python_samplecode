import requests

headers = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "python-script"
}

headers = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "python-script"
}

details = requests.get("https://github.com/kubernetes/kubernetes/pulls",headers=headers, timeout=10)
if  details.status_code == 200:
  pulls=requests.html()

  for i in range(len(pulls)):
   print(pulls(i)["user"]["login"])

else:
    print("Error:", details.status_code)
    print(details.text)