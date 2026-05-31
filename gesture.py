import cv2
import mediapipe as mp


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils


cap = cv2.VideoCapture(0)

print("Project band karne ke liye keyboard par 'q' dabaye.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        continue

    
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    
    results = hands.process(rgb_frame)
    gesture = "Hath dikhaye..."

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            
            landmarks = hand_landmarks.landmark
            tip_ids = [4, 8, 12, 16, 20] 
            fingers = []

            
            if landmarks[tip_ids[0]].x < landmarks[tip_ids[0] - 1].x:
                fingers.append(1)
            else:
                fingers.append(0)

            
            for i in range(1, 5):
                if landmarks[tip_ids[i]].y < landmarks[tip_ids[i] - 2].y:
                    fingers.append(1)
                else:
                    fingers.append(0)

            
            if fingers == [1, 1, 1, 1, 1]:
                gesture = "Khula Hath (Open Palm)"
            elif fingers == [0, 0, 0, 0, 0]:
                gesture = "Mutthi (Fist)"
            elif fingers == [0, 1, 1, 0, 0]:
                gesture = "Victory (Jeet)"
            elif fingers == [1, 0, 0, 0, 0]:
                gesture = "Thumbs Up (Best of Luck)"
            else:
                gesture = f"Ungliya khuli hain: {fingers.count(1)}"

    
    cv2.putText(frame, f"Gesture: {gesture}", (10, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    
    cv2.imshow("Hand Gesture - SkillCraft Task 4", frame)

   
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()