import cv2

def change_aspect_ratio_opencv(input_path, output_path, new_width = 1080, new_height= 1920):
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    fourcc = cv2.VideoWriter_fourcc(*'mp4v') # Codec for output video
    fps = cap.get(cv2.CAP_PROP_FPS)
    out = cv2.VideoWriter(output_path, fourcc, fps, (new_width, new_height))

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        resized_frame = cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_AREA)
        out.write(resized_frame)

    cap.release()
    out.release()
    cv2.destroyAllWindows()
    print(f"Video saved to {output_path} with new aspect ratio.")


x = input("Enter video name\n")
change_aspect_ratio_opencv(x, x[:-5] + "Resized" + x[-5:])