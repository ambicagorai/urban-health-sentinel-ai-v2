def generate_explanation(aqi, temp, humidity):
    if aqi > 200:
        return f"""
🚨 Severe Air Pollution Detected!

AQI: {aqi}
Temperature: {temp}°C

High risk of respiratory diseases and heat stress.

💡 Advice:
Stay indoors, wear mask, avoid outdoor activity.
"""
    elif aqi > 100:
        return f"""
⚠️ Moderate Pollution Level

AQI: {aqi}

May affect sensitive individuals.

💡 Advice:
Limit outdoor exposure and stay hydrated.
"""
    else:
        return f"""
✅ Good Air Quality

AQI: {aqi}

Safe conditions for outdoor activity.
"""