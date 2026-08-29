import sys
import time
import winsound
import pyautogui
import keyboard
from threading import Thread

# Sound
duration = 1000  # milliseconds
freq = 440  # Hz

# Default time (1 min)
time_to_wait = 1
seconds_set = 5
timer = 0
time_intervals = 25         # This value will be multiply by 1 second of sleep

stopThread = False

if len(sys.argv) > 1:
    time_to_wait = int(sys.argv[1])

def check_press():
    global stopThread
    while True:
        if keyboard.is_pressed('esc'):
            stopThread = True

t1 = Thread(target=check_press, daemon=True)
t1.start()

print(f"You have {seconds_set} seconds to set the mouse")
for i in range(1, seconds_set + 1):
    print(i)
    time.sleep(1)

print("Go")
print(f"Time to wait: {time_to_wait} minute(s)")
time_to_wait *= 60
while timer < time_to_wait and not stopThread:
        pyautogui.click()
        timer += time_intervals
        for _ in range(time_intervals):
            if not stopThread:
                time.sleep(1) 

if not stopThread:
    print("Time finished")
    for _ in range(5):
        winsound.Beep(freq, duration)
        time.sleep(.5)
else:
     print("Time cancelled")
