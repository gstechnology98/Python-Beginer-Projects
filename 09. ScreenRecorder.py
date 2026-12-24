import cv2
import numpy as np
import pyautogui

# Automatically match your actual screen resolution
resolution = pyautogui.size()

codec = cv2.VideoWriter_fourcc(*"XVID")
filename = "Recording.avi"
fps = 15.0  # Adjusted for realistic playback speed
out = cv2.VideoWriter(filename, codec, fps, resolution)

cv2.namedWindow("Live", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Live", 480, 270)

while True:
  img = pyautogui.screenshot()
  frame = np.array(img)
  frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

  out.write(frame)
  cv2.imshow("Live", frame)

  if cv2.waitKey(1) == ord("q"):
    break

# Unindented so these only run AFTER you press 'q'
out.release()
cv2.destroyAllWindows()
