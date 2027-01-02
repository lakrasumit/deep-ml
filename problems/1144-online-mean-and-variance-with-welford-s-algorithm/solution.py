def welford_stats(data, ddof=1):
    # data: iterable of numbers
    # return (count, mean, variance)

    if data == []:
        return (0,0.0,0.0)
    count = 1
    curr_mean = 0
    curr_sum = 0

    for i in range(len(data)):

        curr_sum += data[i]
        curr_mean = curr_sum / count 
        count  += 1
    
    variance = 0

    for i in data:

        variance += (i - curr_mean) ** 2

    if count -1 - ddof <= 0:
        variance = 0.0
    else:
        variance /= round(count - 1 - ddof, 4)

    return (count - 1, round(curr_mean, 4),  variance)