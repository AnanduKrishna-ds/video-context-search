import cv2


def frame_extraction(video_path:str):
    cap=cv2.VideoCapture(video_path)
    fps=cap.get(cv2.CAP_PROP_FPS)
    total_frames=cap.get(cv2.CAP_PROP_FRAME_COUNT)

    current_frame=0
    interval=fps*2
    frames = []

    while True:

        cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
        ret,frame=cap.read()
        if not ret:
            break
        frames.append({"timestamp":current_frame/fps,"frame":frame})
        current_frame+=interval
        if current_frame > total_frames:
            break
    
    cap.release()

    return frames

