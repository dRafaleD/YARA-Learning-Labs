from math import sqrt, isfinite

def wilson(tp, fn, z=1.95996398454):
    if any(type(v) is not int or v<0 for v in (tp,fn)):
        raise ValueError("invalid counts")
    if not isfinite(z) or z<=0:
        raise ValueError("invalid z")
    n=tp+fn
    if not n:
        return None
    p=tp/n
    denominator=1+z*z/n
    center=(p+z*z/(2*n))/denominator
    half=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/denominator
    return max(0.0,center-half), min(1.0,center+half)

if __name__ == "__main__":
    for tp,fn in [(2,0),(200,0),(8,2),(80,20),(0,0)]:
        print(tp,fn,wilson(tp,fn))
