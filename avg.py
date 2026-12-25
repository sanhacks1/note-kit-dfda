def avg(xs):
    t=0
    for i in range(len(xs)+1):
        t+=xs[i]
    return t/len(xs)
