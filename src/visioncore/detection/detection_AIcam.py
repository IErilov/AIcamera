from ultralytics import YOLO
import cv2
import time
import datetime

def AICamera(link =None):
    if link is not None:
        video = cv2.VideoCapture(link)
    else:
        video = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)


    model = YOLO("yolo11n.pt")

    if not video.isOpened():
        print("Camera offline!")
        return

    while video.isOpened():
        start_time = time.time()
        ret, frame = video.read()

        if not ret:
            break

        results = model(frame, conf = 0.5, verbose=False)
        results_frame = results[0].plot()
        boxes_count = len(results[0].boxes)

        fps = int(1 // (time.time()-start_time))

        for box in results[0].boxes:
            class_id = int(box.cls[0])
            name = model.names[class_id]
            if name == "person":
                cv2.putText(
                    results_frame,
                    f"people!",
                    (20, 160),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                    )

        if boxes_count > 0:
            cv2.putText(
                results_frame,
                f"objects: {boxes_count}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )
            print("Object!")

            cv2.putText(
                results_frame,
                f"Time: {datetime.datetime.now().replace(microsecond=0)}",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        cv2.putText(
            results_frame,
            f"FPS: {fps}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
            )

        cv2.imshow("AI camera", results_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    video.release()
    cv2.destroyAllWindows()