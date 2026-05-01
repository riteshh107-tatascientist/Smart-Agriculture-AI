def recommend_crop(temp, humidity):
    if temp > 30 and humidity < 40:
        return "Millets / Bajra"
    elif temp < 25:
        return "Wheat / Gram"
    else:
        return "Rice / Maize"