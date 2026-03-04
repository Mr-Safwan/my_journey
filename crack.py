#check for security headers in a website
import requests

url=input("Enter URL:")

r=requests.get(url)
print("Status Code:",r.status_code)

headers=["x-frame-options","content-security-policy","strict-transport-security"]

for h in headers:
    if h in r.headers:
        print(h," is present")
    else:
        print(h,"-> Missing (potential Risk)")
