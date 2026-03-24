# # import cv2
# # import numpy as np
# # import mediapipe as mp
# # from keras.models import load_model

# # # Function to check if key landmarks are visible
# # def inFrame(lst):
# #     if lst[28].visibility > 0.4 and lst[27].visibility > 0.4 and lst[15].visibility > 0.4 and lst[16].visibility > 0.4:
# #         return True
# #     return False

# # # Load the trained model and labels
# # model = load_model("model.h5")
# # label = np.load("labels.npy")

# # holistic = mp.solutions.pose
# # holis = holistic.Pose()
# # drawing = mp.solutions.drawing_utils

# # # Initialize camera
# # cap = cv2.VideoCapture(0)

# # # Check if camera is accessible
# # if not cap.isOpened():
# #     print("Error: Could not access the camera.")
# #     exit()

# # # Process video stream
# # while True:
# #     lst = []
# #     ret, frm = cap.read()

# #     # Check if the frame is captured properly
# #     if not ret:
# #         print("Error: Failed to capture frame.")
# #         continue

# #     window = np.zeros((940, 940, 3), dtype="uint8")

# #     # Flip the frame horizontally (for mirror view)
# #     frm = cv2.flip(frm, 1)

# #     # Convert frame to RGB for MediaPipe processing
# #     res = holis.process(cv2.cvtColor(frm, cv2.COLOR_BGR2RGB))

# #     # Blur the frame (optional for smoothing)
# #     frm = cv2.blur(frm, (4, 4))

# #     # Process pose landmarks if available
# #     if res.pose_landmarks and inFrame(res.pose_landmarks.landmark):
# #         # Extract relative x and y positions of landmarks
# #         for i in res.pose_landmarks.landmark:
# #             lst.append(i.x - res.pose_landmarks.landmark[0].x)
# #             lst.append(i.y - res.pose_landmarks.landmark[0].y)

# #         lst = np.array(lst).reshape(1, -1)

# #         # Predict pose using the model
# #         p = model.predict(lst)
# #         print(f"Prediction probabilities: {p}")  # Debug: check prediction output
# #         pred = label[np.argmax(p)]
# #         print(f"Predicted pose: {pred}")  # Debug: check predicted label

# #         # Display the prediction if confidence is above threshold
# #         if p[0][np.argmax(p)] > 0.75:
# #             cv2.putText(window, pred, (180, 180), cv2.FONT_ITALIC, 1.3, (0, 255, 0), 2)
# #         else:
# #             cv2.putText(window, "Asana is either wrong or not trained", (100, 180), cv2.FONT_ITALIC, 1.8, (0, 0, 255), 3)
# #     else:
# #         cv2.putText(frm, "Make sure the full body is visible", (100, 450), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 3)

# #     # Draw pose landmarks on the frame
# #     drawing.draw_landmarks(frm, res.pose_landmarks, holistic.POSE_CONNECTIONS,
# #                            connection_drawing_spec=drawing.DrawingSpec(color=(255, 255, 255), thickness=6),
# #                            landmark_drawing_spec=drawing.DrawingSpec(color=(0, 0, 255), circle_radius=3, thickness=3))

# #     # Resize the original frame and overlay it on the window
# #     window[420:900, 170:810, :] = cv2.resize(frm, (640, 480))

# #     # Display the window
# #     cv2.imshow("window", window)

# #     # Exit on 'ESC' key
# #     if cv2.waitKey(1) == 27:  
# #         print("Exiting...")
# #         cap.release()
# #         cv2.destroyAllWindows()
# #         break
# import cv2
# import numpy as np
# import mediapipe as mp
# from keras.models import load_model

# # Function to check if key body landmarks are visible
# def inFrame(lst):
#     if lst[28].visibility > 0.6 and lst[27].visibility > 0.6 and lst[15].visibility > 0.6 and lst[16].visibility > 0.6:
#         return True
#     return False

# # Load the trained model and labels
# model = load_model("model.h5")
# label = np.load("labels.npy")

# # Initialize MediaPipe Pose module
# holistic = mp.solutions.pose
# holis = holistic.Pose()
# drawing = mp.solutions.drawing_utils

# # Try different camera indexes and handle errors
# cap = None
# for i in range(5):  # Try up to 5 camera indexes
#     cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)  # Use DirectShow for Windows compatibility
#     if cap.isOpened():
#         print(f"Successfully opened camera index {i}")
#         break
# else:
#     print("Error: Could not access any camera.")
#     exit()

# while True:
#     lst = []
#     ret, frm = cap.read()

#     if not ret:
#         print("Error: Failed to capture frame from the camera.")
#         break

#     window = np.zeros((940, 940, 3), dtype="uint8")

#     frm = cv2.flip(frm, 1)  # Flip frame horizontally for a mirror effect
#     res = holis.process(cv2.cvtColor(frm, cv2.COLOR_BGR2RGB))  # Process frame to extract pose landmarks

#     frm = cv2.blur(frm, (4, 4))  # Optional: blur for noise reduction
#     if res.pose_landmarks and inFrame(res.pose_landmarks.landmark):
#         for i in res.pose_landmarks.landmark:
#             lst.append(i.x - res.pose_landmarks.landmark[0].x)
#             lst.append(i.y - res.pose_landmarks.landmark[0].y)

#         lst = np.array(lst).reshape(1, -1)  # Reshape for prediction
#         p = model.predict(lst)  # Predict pose class
#         pred = label[np.argmax(p)]  # Get the predicted pose label

#         if p[0][np.argmax(p)] > 0.75:  # Confidence threshold
#             cv2.putText(window, pred, (180, 180), cv2.FONT_ITALIC, 1.3, (0, 255, 0), 2)
#         else:
#             cv2.putText(window, "Asana is either wrong or not trained", (100, 180), cv2.FONT_ITALIC, 1.8, (0, 0, 255), 3)
#     else:
#         cv2.putText(frm, "Make sure the full body is visible", (100, 450), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 3)

#     # Draw landmarks on the frame
#     drawing.draw_landmarks(frm, res.pose_landmarks, holistic.POSE_CONNECTIONS,
#                            connection_drawing_spec=drawing.DrawingSpec(color=(255, 255, 255), thickness=6),
#                            landmark_drawing_spec=drawing.DrawingSpec(color=(0, 0, 255), circle_radius=3, thickness=3))

#     # Display the frame in the window
#     window[420:900, 170:810, :] = cv2.resize(frm, (640, 480))

#     # Show the window with the camera feed
#     cv2.imshow("window", window)

#     # Exit the loop if 'ESC' is pressed
#     if cv2.waitKey(1) == 27:
        
#         cv2.destroyAllWindows()
#         cap.release()
#         break

import cv2
import numpy as np
import mediapipe as mp
from tensorflow.keras.models import load_model  # Updated to use tf.keras

# Function to check if key body landmarks are visible
def inFrame(lst):
    if lst[28].visibility > 0.6 and lst[27].visibility > 0.6 and lst[15].visibility > 0.6 and lst[16].visibility > 0.6:
        return True
    return False

# Load the trained model and labels
try:
    model = load_model("model.h5")
    label = np.load("labels.npy")
except Exception as e:
    print("Error loading model or labels:", e)
    exit()

# Initialize MediaPipe Pose module
holistic = mp.solutions.pose
holis = holistic.Pose()
drawing = mp.solutions.drawing_utils

# Try different camera indexes and handle errors
cap = None
for i in range(5):  # Try up to 5 camera indexes
    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)  # Use DirectShow for Windows compatibility
    if cap.isOpened():
        print(f"Successfully opened camera index {i}")
        break
else:
    print("Error: Could not access any camera.")
    exit()

while True:
    lst = []
    ret, frm = cap.read()

    if not ret:
        print("Error: Failed to capture frame from the camera.")
        break

    window = np.zeros((940, 940, 3), dtype="uint8")

    frm = cv2.flip(frm, 1)  # Flip frame horizontally for a mirror effect
    res = holis.process(cv2.cvtColor(frm, cv2.COLOR_BGR2RGB))  # Process frame to extract pose landmarks

    frm = cv2.blur(frm, (4, 4))  #  blur for noise reduction
    if res.pose_landmarks and inFrame(res.pose_landmarks.landmark):
        for i in res.pose_landmarks.landmark:
            lst.append(i.x - res.pose_landmarks.landmark[0].x)
            lst.append(i.y - res.pose_landmarks.landmark[0].y)

        lst = np.array(lst).reshape(1, -1)  # Reshape for prediction
        p = model.predict(lst)  # Predict pose class
        pred = label[np.argmax(p)]  # Get the predicted pose label

        if p[0][np.argmax(p)] > 0.75:  # Confidence threshold
            cv2.putText(window, pred, (180, 180), cv2.FONT_ITALIC, 1.3, (0, 255, 0), 2)
        else:
            cv2.putText(window, "Asana is either wrong or not trained", (100, 180), cv2.FONT_ITALIC, 1.8, (0, 0, 255), 3)
    else:
        cv2.putText(frm, "Make sure the full body is visible", (100, 450), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 3)

    # Draw landmarks on the frame
    drawing.draw_landmarks(frm, res.pose_landmarks, holistic.POSE_CONNECTIONS,
                           connection_drawing_spec=drawing.DrawingSpec(color=(255, 255, 255), thickness=6),
                           landmark_drawing_spec=drawing.DrawingSpec(color=(0, 0, 255), circle_radius=3, thickness=3))

    # Display the frame in the window
    window[420:900, 170:810, :] = cv2.resize(frm, (640, 480))

    # Show the window with the camera feed
    cv2.imshow("window", window)

    # Exit the loop if 'ESC' is pressed
    if cv2.waitKey(1) == 27:
        cv2.destroyAllWindows()
        cap.release()
        break
