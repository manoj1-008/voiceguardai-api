import random
import time

def mock_detect(media_type):
    start = time.time()

    prediction = random.choice(["real", "fake"])
    confidence = round(random.uniform(0.65, 0.95), 2)

    processing_time = int((time.time() - start) * 1000)

    return {
        "media_type": media_type,
        "prediction": prediction,
        "confidence": confidence,
        "processing_time_ms": processing_time
    }
