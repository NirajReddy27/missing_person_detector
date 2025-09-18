# Missing Person Detection System

## 📌 Overview
This project is a **Missing Person Detection System** built using Python, OpenCV, and dlib’s face recognition.  
It can detect and recognize faces in images or videos by comparing them with a database of known faces.  
The main use-case is to help identify missing persons by matching captured images against a set of pre-registered profiles.

---

## ⚙️ Features
- Detects faces in real-time from webcam or video feed.
- Compares detected faces with a stored dataset (`known_faces/`).
- Identifies and labels recognized persons.
- Provides flexibility to add new faces to the dataset.
- Modular and easy-to-extend design.

---

## 🛠️ Technologies Used
- **Python 3**
- **OpenCV** – For image/video processing
- **dlib** – For face detection & recognition
- **CMake & Visual Studio Build Tools** (Windows only, required for dlib installation)
- **NumPy** – For numerical operations

---

## 📂 Project Structure
missing-person-detection/
├── detector.py 
├── known_faces/ 
├── venu/ 
├── requirements.txt 
└── README.md 