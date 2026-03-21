import cv2
import numpy as np
import time

# ── 1. Setup Camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
# Force high resolution for 'normal camera' quality
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not cap.isOpened():
    cap = cv2.VideoCapture(0)

# ─────────────────────────────────────────────────────────────────
# STEP 1: Background Capture
# ─────────────────────────────────────────────────────────────────
print("Capturing background... Please stay out of the frame!")

# Wait for camera auto-exposure to adjust to the light
for _ in range(40):
    cap.read()

# Capture many frames and take the median to remove any movement/noise
bg_buffer = []
for i in range(30):
    ret, frame = cap.read()
    if ret:
        frame = cv2.flip(frame, 1)
        bg_buffer.append(frame)
        
        # Simple loading bar
        preview = frame.copy()
        cv2.rectangle(preview, (100, 350), (100 + (i*30), 380), (0, 255, 0), -1)
        cv2.putText(preview, "PREPARING BACKGROUND...", (100, 330), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow("Invisible Dark Blue Cloth", preview)
        cv2.waitKey(1)

background = np.median(bg_buffer, axis=0).astype(np.uint8)
print("Background Ready.")

# ─────────────────────────────────────────────────────────────────
# STEP 2: Main Invisibility Loop
# ─────────────────────────────────────────────────────────────────

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    
    # ── 1. Detection (HSV)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # UPDATED RANGE:
    # Since you are in a dark room with a bright window, the blue on the phone 
    # looks very desaturated. We lower the Saturation floor but stay in True Blue Hue.
    # Hue: 100-130 (True Blue)
    # Saturation: 50+ (Increased sensitivity for dark environments)
    # Value: 30+ (Ignore pure black/shadows)
    lower_blue = np.array([100, 50, 30])
    upper_blue = np.array([135, 255, 255])
    
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # ── 2. Mask Cleaning
    # Use simple morphology to remove noise without making it 'blur'
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=1)

    # ── 3. Absolute Replacement (100% Transparent, No Ghosting)
    # We create the final image by taking the background WHERE the mask is white,
    # and taking the live frame WHERE the mask is black.
    # This is a sharp binary switch. 
    output = np.where(mask[:, :, None] == 255, background, frame)

    # ── 4. Show Result
    cv2.imshow("Invisible Dark Blue Cloth", output)

    # ESC or 'q' to quit
    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
