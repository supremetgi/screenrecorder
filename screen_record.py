# import cv2
# import numpy as np
# import pyautogui
# import datetime

# # Screen resolution (change if needed)
# SCREEN_SIZE = (1920, 1080)

# # Output file name with timestamp
# filename = f"screen_record_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.avi"

# # Define codec and create VideoWriter object
# fourcc = cv2.VideoWriter_fourcc(*"XVID")
# out = cv2.VideoWriter(filename, fourcc, 20.0, SCREEN_SIZE)

# print("Recording... Press Ctrl+C to stop.")

# try:
#     while True:
#         # Take screenshot
#         img = pyautogui.screenshot()

#         # Convert to numpy array
#         frame = np.array(img)

#         # Convert from RGB (PIL) to BGR (OpenCV)
#         frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

#         # Write frame to file
#         out.write(frame)

#         # Optional: show live preview
#         cv2.imshow("Recording", frame)

#         # Stop with "q"
#         if cv2.waitKey(1) == ord("q"):
#             break

# except KeyboardInterrupt:
#     print("\nRecording stopped manually.")

# finally:
#     out.release()
#     cv2.destroyAllWindows()
#     print(f"Video saved as {filename}")

import cv2
import numpy as np
import mss
import datetime

# Screen resolution (adjust if needed)
SCREEN_SIZE = (1920, 1080)

# Output file name
filename = f"screen_record_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"

# Define codec (MP4 / H.264 for better clarity)
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(filename, fourcc, 30.0, SCREEN_SIZE)

# Create an MSS instance for fast capture
sct = mss.mss()

monitor = {"top": 0, "left": 0, "width": SCREEN_SIZE[0], "height": SCREEN_SIZE[1]}

print("Recording... Press Q in window to stop.")

try:
    while True:
        # Capture screen
        img = np.array(sct.grab(monitor))

        # Remove alpha channel (RGBA -> RGB)
        frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        # Write frame
        out.write(frame)

        # Optional: show live preview
        cv2.imshow("Recording", frame)

        # Stop with Q
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

except KeyboardInterrupt:
    print("\nStopped by user.")

finally:
    out.release()
    cv2.destroyAllWindows()
    print(f"Video saved as {filename}")
