def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    
    x = 0

    for i in range(len(forecast)):
        x += (actual[i] - forecast[i]) ** 2
    
    return x / len(forecast)