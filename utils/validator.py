from config import ALLOWED_AUDIO, ALLOWED_VIDEO

def allowed_file(filename):
    if "." not in filename:
        return False, None

    ext = filename.rsplit(".", 1)[1].lower()

    if ext in ALLOWED_AUDIO:
        return True, "audio"
    if ext in ALLOWED_VIDEO:
        return True, "video"

    return False, None
