def match(taste, movie):
    b=0
    for i in range(len(taste)):
        b +=taste[i]*movie[i]
    return b