
def merge_caption(segments,frames):

    for i in range(len(frames)):

        caption=frames[i]["caption"]
        timestamp=frames[i]["timestamp"]
        for j in range(len(segments)):
            start=segments[j]["start"]
            end=segments[j]["end"]

            if start<=timestamp and timestamp<=end :

                if "captions" not in segments[j]:
                    segments[j]["captions"]=[caption]
                else:
                    segments[j]["captions"].append(caption)

    return segments