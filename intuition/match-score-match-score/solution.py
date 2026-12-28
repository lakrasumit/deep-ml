def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    # [2, -1, 0, 1]
    # [1, 0, 0, 0]

    x = 0
    for i in range(len(taste)):
        x += taste[i] * movie[i]
    
    return x
