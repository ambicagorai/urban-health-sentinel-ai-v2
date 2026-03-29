def predict_risk(aqi, temp, humidity):
    score = 0

    if aqi > 200:
        score += 50
    elif aqi > 100:
        score += 30
    else:
        score += 10

    if temp > 40:
        score += 30
    elif temp > 30:
        score += 20
    else:
        score += 10

    if humidity > 80:
        score += 20
    elif humidity > 50:
        score += 10

    if score >= 80:
        return "High Risk", score
    elif score >= 50:
        return "Medium Risk", score
    else:
        return "Low Risk", score