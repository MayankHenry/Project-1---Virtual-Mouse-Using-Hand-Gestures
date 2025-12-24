🖱️ AI Virtual Mouse Using Hand Gestures
Project Overview
This project is a contactless human-computer interaction (HCI) system that allows users to control their computer mouse using hand gestures. By leveraging Computer Vision and AI, the system tracks the user's hand in real-time through a webcam, mapping finger movements to cursor coordinates and recognizing gestures for clicking.

Key Features:

Real-time Tracking: Uses MediaPipe to detect hand landmarks with high precision.

Cursor Control: Maps the Index Finger's position to the computer screen.

Clicking Mechanism: Simulates a mouse click when the Index Finger and Thumb pinch together.

Motion Smoothing: Implements a smoothing algorithm to prevent cursor jitter and ensure a fluid user experience.

Tech Stack
Language: Python 3.11

Computer Vision: OpenCV (cv2)

AI Model: Google MediaPipe (Hand Tracking)

Automation: PyAutoGUI (Mouse Control)

Math: NumPy / Math module (Distance calculations)

Installation & Setup
1. Prerequisites
Ensure you have Python installed (Python 3.11 is recommended for MediaPipe compatibility).

2. Install Dependencies
Run the following command to install the required libraries:
pip install opencv-python mediapipe pyautogui

pip install opencv-python mediapipe pyautogui
3. Run the Project
Navigate to the project directory and run the script:
python virtual_mouse.py


How It Works (Logic):-

Detection: The webcam captures video frames which are processed by MediaPipe Hands. The model identifies 21 landmarks on the hand (knuckles, fingertips, wrist).

Tracking:

Cursor Movement: The system tracks Landmark #8 (Index Finger Tip).

Clicking: The system tracks Landmark #4 (Thumb Tip).

Coordinate Mapping:

The webcam coordinates (e.g., 640x480) are converted to the screen's resolution (e.g., 1920x1080) using linear interpolation.

Smoothing:

To reduce camera noise/shaking, the current position is averaged with previous positions:

Current_Pos = Previous_Pos + (Target_Pos - Previous_Pos) / Smoothing_Factor

Action Trigger:

The Euclidean distance between the Index Finger and Thumb is calculated.

If Distance < 30 pixels, a click() event is triggered via PyAutoGUI.