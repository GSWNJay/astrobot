import pyautogui as pag
import PIL.Image
import os

raw_path = '~/Documents/Projects/Team/astrobot/examples/Njabulo/pyautogui_examples/'
user_path = os.path.expanduser(raw_path)

print(user_path)

pag.screenshot(user_path + 'current_code.png')
img = PIL.Image.open(user_path + 'current_code.png')

pag.FAILSAFE = True

# Return current position
#while (pag.FAILSAFE):
x, y = pag.position()
print(f"Mouse at: {x}, {y}")

pag.moveTo(1290, 400, duration=1.5)
print(f"Mouse at: {pag.position()}")

#pag.doubleClick('win')
#pag.PAUSE = 1

