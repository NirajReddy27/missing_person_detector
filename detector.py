import cv2
import face_recognition
import os
import sys

# Path to known faces folder
KNOWN_FACES_DIR = "known_faces"
PHOTO_NAME = "missing.jpg"  # photo file name

def load_missing_person():
    photo_path = os.path.join(KNOWN_FACES_DIR, PHOTO_NAME)

    # Check if file exists
    if not os.path.exists(photo_path):
        print(f"[ERROR] Photo not found at {photo_path}")
        sys.exit(1)

    # Load image
    image = face_recognition.load_image_file(photo_path)

    # Detect faces
    face_locations = face_recognition.face_locations(image)

    if len(face_locations) == 0:
        print("[ERROR] No face detected. Please re-upload a clear photo and restart.")
        sys.exit(1)
    elif len(face_locations) > 1:
        print("[ERROR] Multiple faces detected. Please re-upload a photo with only ONE face and restart.")
        sys.exit(1)

    # Get encoding for the face
    encoding = face_recognition.face_encodings(image)[0]
    print("[INFO] Missing person photo loaded successfully.")

    return encoding


def start_camera(missing_encoding):
    video_capture = cv2.VideoCapture(0)  # 0 = default webcam

    if not video_capture.isOpened():
        print("[ERROR] Could not access webcam.")
        sys.exit(1)

    print("[INFO] Starting live camera feed... Press 'Q' to quit.")

    while True:
        ret, frame = video_capture.read()
        if not ret:
            print("[ERROR] Failed to capture frame. Exiting.")
            break

        # Convert to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detect faces in current frame
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            # Compare detected face with missing person
            match = face_recognition.compare_faces([missing_encoding], face_encoding, tolerance=0.5)

            if match[0]:
                # Draw green box + label
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                cv2.putText(frame, "Missing Person", (left, top - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

        # Show video
        cv2.imshow("Missing Person Detector", frame)

        # Exit on 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    missing_encoding = load_missing_person()
    start_camera(missing_encoding)
