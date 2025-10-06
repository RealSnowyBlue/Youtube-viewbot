import webbrowser
import time 
import os 
 
url = "https://www.youtube.com/shorts/vM9F6s8703Y"
refresh = 60
count = 100000
 
def openURL():
    for i in range(count):
        webbrowser.open(url)
        print(f"Webpage has been viewed ({i+1}/{count})")
        time.sleep(refresh)
 
openURL()
