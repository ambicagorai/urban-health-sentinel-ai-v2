def recommend_action(risk):
    if risk == "High Risk":
        return "Avoid outdoor activity, wear mask, stay hydrated. Authorities should issue alerts."
    elif risk == "Medium Risk":
        return "Limit outdoor exposure and monitor health."
    else:
        return "Conditions are safe."