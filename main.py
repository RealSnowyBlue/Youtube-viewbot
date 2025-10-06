import webbrowser
import time 
import os 
 
url = input("https://www.youtube.com/shorts/vM9F6s8703Y")
refresh = input("60")
count = input("100000 ")
 
def openURL():
    webbrowser.open(url)
    time.sleep(int(refresh))
    
    for i in range(int(count)):
        print("Webpage has been viewed")
        openURL()
 
openURL()