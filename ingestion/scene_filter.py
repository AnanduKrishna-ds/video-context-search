import cv2

def frame_filter(frames:list):

    filtered_frame=[]
    filtered_frame.append(frames[0])


    for i in range(1,len(frames)-1):
        img_current=frames[i]["frame"]
        img_last_kept=filtered_frame[-1]["frame"]
        diff=cv2.absdiff(img_current,img_last_kept) 
        score=diff.mean()
        if score>10.0:
                filtered_frame.append(frames[i])

    return filtered_frame


