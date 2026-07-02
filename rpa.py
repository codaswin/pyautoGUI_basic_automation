import pyautogui
import time

pyautogui.FAILSAFE = True

pyautogui.PAUSE = 3.0

time.sleep(2)

pyautogui.press('win')
time.sleep(1)
pyautogui.typewrite('chrome', interval= 0.2)
time.sleep(1)
pyautogui.press('enter')
time.sleep(5)

print('step 2: Opening the new tab')
pyautogui.hotkey('ctrl', 't')
time.sleep(2)

print('Step 3: Typing the site link')
pyautogui.typewrite('https://en.wikipedia.org/wiki/Artificial_intelligence', interval= 0.1)
time.sleep(2)
pyautogui.press('enter')
time.sleep(3)

print('Step 4: Selecting all and coping the data')
pyautogui.moveTo(491, 333, duration=2)
pyautogui.dragTo(1002, 512, duration=2)
time.sleep(1)
pyautogui.hotkey('ctrl', 'c')

print('Step 5: opening whatsapp')
pyautogui.hotkey('ctrl', 't')
time.sleep(1)
pyautogui.moveTo(897, 540, duration= 2)
pyautogui.click(897, 540)
time.sleep(13)

print('Step 6: Pasting it....')
pyautogui.moveTo(398, 601, duration= 2)
pyautogui.click(398, 601)
pyautogui.hotkey('ctrl', 'v')
time.sleep(1)
pyautogui.press('enter')

