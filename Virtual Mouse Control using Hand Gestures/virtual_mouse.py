import cv2
import mediapipe as mp
import pyautogui
import math

pyautogui.PAUSE = 0   # Fixes the lag
smoothening = 5       # Higher number = smoother but slower

# Initialize Hand Tracking
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Get Screen Size
screen_w, screen_h = pyautogui.size()

# Variables for smoothing
plocX, plocY = 0, 0  # Previous Location
clocX, clocY = 0, 0  # Current Location

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    if not success:
        break
    
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame_h, frame_w, _ = frame.shape
    
    results = hands.process(rgb_frame)
    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # --- 1. MOVEMENT (Index Finger) ---
            landmark_8 = hand_landmarks.landmark[8]
            
            # Raw coordinates from camera
            x = int(landmark_8.x * frame_w)
            y = int(landmark_8.y * frame_h)
            
            # Draw Index Finger
            cv2.circle(frame, (x, y), 10, (0, 255, 255), cv2.FILLED)
            
            # Map to Screen Coordinates
            # (We map the camera range to the screen range)
            target_x = screen_w / frame_w * x
            target_y = screen_h / frame_h * y
            
            # --- SMOOTHING LOGIC ---
            # Linearly interpolate between previous location and target location
            clocX = plocX + (target_x - plocX) / smoothening
            clocY = plocY + (target_y - plocY) / smoothening
            
            # Move Mouse to smoothed location
            pyautogui.moveTo(clocX, clocY)
            
            # Update previous location for next loop
            plocX, plocY = clocX, clocY
            
            # --- 2. CLICKING (Thumb) ---
            landmark_4 = hand_landmarks.landmark[4]
            thumb_x = int(landmark_4.x * frame_w)
            thumb_y = int(landmark_4.y * frame_h)
            
            cv2.circle(frame, (thumb_x, thumb_y), 10, (0, 255, 255), cv2.FILLED)
            
            # Calculate Distance (using raw coordinates for responsiveness)
            distance = math.sqrt((x - thumb_x)**2 + (y - thumb_y)**2)
            
            if distance < 30:
                pyautogui.click()

    cv2.imshow('Virtual Mouse', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()