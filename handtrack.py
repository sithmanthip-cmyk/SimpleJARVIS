
# handtrack.py
import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

BUTTON_X, BUTTON_Y, BUTTON_W, BUTTON_H = 100, 100, 150, 80

def check_virtual_touch():
    cap = cv2.VideoCapture(0)

    with mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.5
    ) as hands:

        while cap.isOpened():
            success, frame = cap.read()
            if not success:
                continue

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(rgb)

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    h, w, _ = frame.shape
                    x = int(hand_landmarks.landmark[8].x * w)
                    y = int(hand_landmarks.landmark[8].y * h)

                    cv2.circle(frame, (x, y), 10, (255, 0, 0), -1)

                    if BUTTON_X < x < BUTTON_X + BUTTON_W and BUTTON_Y < y < BUTTON_Y + BUTTON_H:
                        print("👉 Virtual button touched!")

                    mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            cv2.rectangle(frame, (BUTTON_X, BUTTON_Y), (BUTTON_X + BUTTON_W, BUTTON_Y + BUTTON_H), (0, 255, 0), 2)
            cv2.putText(frame, "TOUCH", (BUTTON_X + 10, BUTTON_Y + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

            cv2.imshow('Hand Tracker', frame)
            if cv2.waitKey(1) & 0xFF == 27:
                break

    cap.release()
    cv2.destroyAllWindows()
