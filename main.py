import cv2
import mediapipe as mp
import pyautogui

cam = cv2.VideoCapture(0)

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

screen_w, screen_h = pyautogui.size()

while True:
    _, frame = cam.read()
    if not _:
        break
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)


    output = face_mesh.process(rgb_frame)
    landmark_points = output.multi_face_landmarks
    frame_h, frame_w, _ = frame.shape

    if landmark_points:
        landmarks = landmark_points[0].landmark

        # চোখের মণির ল্যান্ডমার্ক দিয়ে মাউস মুভমেন্ট
        # ৪৭৪ থেকে ৪৭৮ নম্বর ল্যান্ডমার্ক চোখের জন্য ব্যবহৃত হয়
        eye_points = landmarks[474:478]
        for id, landmark in enumerate(eye_points):
            x = int(landmark.x * frame_w)
            y = int(landmark.y * frame_h)
            cv2.circle(frame, (x, y), 3, (0, 255, 0))  # চোখে বিন্দু দেখাবে

            if id == 1:  # মাউস নাড়ানোর লজিক
                screen_x = screen_w / frame_w * x
                screen_y = screen_h / frame_h * y
                pyautogui.moveTo(screen_x, screen_y)

        # ক্লিক করার লজিক (বাম চোখের পলক ফেললে ক্লিক হবে)
        left_eye = [landmarks[145], landmarks[159]]
        for landmark in left_eye:
            x = int(landmark.x * frame_w)
            y = int(landmark.y * frame_h)
            cv2.circle(frame, (x, y), 3, (0, 255, 255))  # পলক ডিটেকশন বিন্দু

        # যদি চোখের পাতার দূরত্ব খুব কমে যায় (পলক ফেলে)
        if (left_eye[0].y - left_eye[1].y) < 0.004:
            pyautogui.click()
            pyautogui.sleep(1)  # বারবার ক্লিক হওয়া আটকাতে ছোট বিরতি

    # স্ক্রিনে ভিডিও দেখানো
    cv2.imshow('Eye Controlled Mouse', frame)

    # 'q' চাপলে প্রোগ্রাম বন্ধ হবে
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()