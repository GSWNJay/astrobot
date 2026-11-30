# AstroBot Learning Path

Here is our structured journey to building AstroBot.  With this plan we should pull off this rocket science across all four main technologies.


## Phase 1: PyAutoGUI - Computer Automation

**Goal:** Control your computer programmatically  

Documentation: Installation - https://pyautogui.readthedocs.io/en/latest/install.html  
Cheat sheet (Quick start) - https://pyautogui.readthedocs.io/en/latest/quickstart.html#

### Week 1: Basics

#### Day 1-2: Mouse Control

- [ ] Install PyAutoGUI
- [ ] Learn `pyautogui.position()` - get mouse position
- [ ] Learn `pyautogui.moveTo()` - move mouse
- [ ] Learn `pyautogui.click()` - click mouse
- [ ] **Exercise:** Create a script that moves mouse in a square pattern

**Example to try:**
```bash 
# For Linux run once per session to allow any local user/program on this machine to access the display.
xhost +local: 
```
Add it to `~/.bashrc` file if it permanently solves the display access issue

```python
import pyautogui
import time

# Get current position
x, y = pyautogui. position()
print(f"Mouse at: {x}, {y}")

# Move mouse smoothly
pyautogui.moveTo(100, 100, duration=1)
pyautogui.click()
```

#### Day 3-4: Keyboard Control
- [ ] Learn `pyautogui.write()` - type text
- [ ] Learn `pyautogui.press()` - press keys
- [ ] Learn `pyautogui.hotkey()` - keyboard shortcuts
- [ ] **Exercise:** Automate opening Notepad and typing a message

Hint - Try to only adapt to Keyboard Keys and shortcuts, example for different device types use the following:
- MacOS `pyautogui.hotkey("command", "a")` to select everything
- Linux/Windows `pyautogui.press("win")` to press the window button

#### Day 5-7: Screenshots & Image Recognition
- [ ] Learn `pyautogui.screenshot()` - capture screen
- [ ] Learn `pyautogui.locateOnScreen()` - find images
- [ ] **Project:** Build a simple bot that clicks a button when it appears

Note: Screenshot functionality requires the Pillow module. 
- MacOS X uses the screencapture command, which comes with the operating system. 
- Linux (Zorin OS specifically) run `sudo apt install gnome-screenshot`. Linux also needs the scrot command, which can be installed by running `sudo apt-get install scrot`.

### Week 2: Mini-Project
- [ ] **Project:** Build a "Desktop Assistant" that: 
  - Opens applications on command
  - Types pre-defined messages
  - Takes screenshots at intervals

**Resources:**
- [PyAutoGUI Documentation](https://pyautogui.readthedocs.io/)
- Place any samples in your `examples/pyautogui_examples/<YOUR_NAME>/` as reference code

---