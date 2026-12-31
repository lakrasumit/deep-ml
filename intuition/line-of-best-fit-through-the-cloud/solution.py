def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best

    xy = 0
    x2 = 0

    for i in range(len(xs)):
        xy += xs[i] * ys[i]
        x2 += xs[i] * xs[i]
    
    return xy / x2

    
    
