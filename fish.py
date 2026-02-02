import pyautogui
from time import sleep
import glob
import os
from PIL import Image

# SOURCE: https://stackoverflow.com/questions/33936056/detect-a-colour-based-on-its-rgb
def isRed(rgb):
     if((rgb[0]-rgb[1])>50 and (rgb[0]-rgb[2])>50):
          return True
     else:
          return False

# SOURCE: https://stackoverflow.com/questions/25102461/python-rgb-matrix-of-an-image
def redPixelsInImage(path):
    try:
        img = Image.open(path)
        pixels = list(img.getdata())
    except:
        return 100

    counter = 0
    for pixel in pixels:
        if isRed(pixel):
            counter+=1
    return counter   
 
# SOURCE: https://stackoverflow.com/questions/323515/how-to-get-the-name-of-an-open-file/324326   
def getLatestScreenshotPath():
    try:
       list_of_files = glob.glob('/home/alexander/.minecraft/screenshots/*')
       latest_file = max(list_of_files, key=os.path.getctime)
       return latest_file
    except:
        return ""

# SOURCE: https://stackoverflow.com/questions/185936/how-to-delete-the-contents-of-a-folder
def clearScreenshots():
    try:
    	files = glob.glob('/home/alexander/.minecraft/screenshots/*')
    	for f in files:
            os.remove(f)
    except:
        print("Error in clearScreenshots()")

while True:
    # Take screenshot
    pyautogui.hotkey('f2')

    # Get latest screenshot
    latestScreenshotPath = getLatestScreenshotPath()
    
    if(latestScreenshotPath != ""):
        # Calc number of red pixels in screenshot
        redPixels = redPixelsInImage(latestScreenshotPath)
        print(redPixels)

        # No bobber?
        if(redPixels < 8):
            # Catch fish
            pyautogui.hotkey('g')
            sleep(1)

        clearScreenshots()

    sleep(0.5)
