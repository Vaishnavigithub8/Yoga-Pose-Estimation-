# Yoga-Pose-Estimation-
Yoga Pose Estimation using MediaPipe and Fully Connected Neural Network (FCNN) to detect and classify yoga poses in real-time using webcam input.
# Yoga Pose Estimation / Yoga Asana Classifier

##  Project Overview

The Yoga Pose Estimation / Yoga Asana Classifier** is a computer vision-based project that detects and classifies yoga poses in real-time using a webcam.
The system uses the **MediaPipe Pose model to detect human body key points and a **Fully Connected Neural Network (FCNN)** to classify the detected poses.

This project was developed to demonstrate how deep learning and pose estimation techniques can be used for fitness monitoring and yoga training assistance.

---

##  Objectives

* Detect human body key points using MediaPipe
* Classify yoga poses using a Fully Connected Neural Network (FCNN)
* Provide real-time pose prediction using webcam input
* Improve accuracy of pose detection using trained dataset
* Build a simple and user-friendly yoga pose classification system

---

##  Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* TensorFlow / Keras
* VS Code

---

##  System Architecture

1. Capture video input from webcam
2. Detect body key points using MediaPipe
3. Store key point data in `.npy` format
4. Train Fully Connected Neural Network (FCNN) model
5. Predict yoga pose in real-time

---

##  Project Structure

```
Yoga-Pose-Estimation/
│
├── data_collection.py
├── data_training.py
├── inference.py
├── poses_dataset/
│
├── model/
│   └── pose_model.h5
│
├── utils/
│
└── README.md
```

---

##  Supported Yoga Poses

* Tadasana
* Urdhva Hastasana
* Uttanasana
* Ardha Uttanasana
* Chaturanga
* Urdhva Mukha Svanasana
* Adho Mukha Svanasana
* Padmasana
* Veerabhadrasana

---

##  Installation

### Step 1: Clone the repository

```
git clone https://github.com/your-username/yoga-pose-estimation.git
```

### Step 2: Navigate to project folder

```
cd yoga-pose-estimation
```

### Step 3: Install dependencies

```
pip install opencv-python
pip install mediapipe
pip install numpy
pip install tensorflow
```


##  How to Run the Project

### Step 1: Collect Pose Data

```
python data_collection.py
```

### Step 2: Train the Model

```
python data_training.py
```

### Step 3: Run Pose Detection

```
python inference.py
```

The system will open the webcam and start detecting yoga poses in real-time.

---

 Model Details

* Model Type: Fully Connected Neural Network (FCNN)
* Input: 33 body key points from MediaPipe
* Output: Predicted yoga pose
* Accuracy: Approximately **75%**

---

 Future Improvements

* Add more yoga poses
* Improve model accuracy
* Deploy as a web or mobile application
* Add posture correction feedback
* Use advanced deep learning models


Conclusion

This project demonstrates how pose estimation and deep learning can be used to classify yoga poses in real-time. It highlights the practical application of computer vision in health and fitness systems.
