import cv2
import os


def capture_face(voter_id):

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Camera not opening âŒ")
        return None

    frame = None

    print("ðŸ“¸ Press ESC to capture")

    try:
        while True:

            ret, img = cap.read()

            if not ret:
                continue

            frame = img.copy()

            cv2.imshow("Capture Face", img)

            if cv2.waitKey(1) & 0xFF == 27:
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()

    if frame is None:
        print("âŒ No frame")
        return None

    base_dir = os.path.dirname(os.path.abspath(__file__))

    folder = os.path.join(
        base_dir,
        "static",
        "faces"
    )

    os.makedirs(folder, exist_ok=True)

    # Temporary image: do not overwrite registered photo yet
    path = os.path.join(
        folder,
        f"temp_{voter_id}.jpg"
    )

    success = cv2.imwrite(path, frame)

    if success:
        print("âœ… TEMPORARY IMAGE SAVED:", path)
        return path

    print("âŒ SAVE FAILED")

    return None
