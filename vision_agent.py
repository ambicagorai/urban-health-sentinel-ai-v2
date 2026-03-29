import numpy as np

def analyze_image(image):
    img_array = np.array(image)
    avg_color = img_array.mean()

    if avg_color < 100:
        return "⚠️ Possible pollution or smoke detected (dark image patterns)"
    elif avg_color < 180:
        return "⚠️ Moderate environmental concern detected"
    else:
        return "✅ Environment appears clean"