from fractions import Fraction

def metrics(tp,fp,fn,tn):
    if any(type(x) is not int or x<0 for x in (tp,fp,fn,tn)):
        raise ValueError("invalid counts")
    def ratio(a,b):
        return Fraction(a,b) if b else None
    return {"precision":ratio(tp,tp+fp),"recall":ratio(tp,tp+fn),
            "accuracy":ratio(tp+tn,tp+fp+fn+tn)}

if __name__=="__main__":
    assert metrics(2,1,2,5)=={"precision":Fraction(2,3),"recall":Fraction(1,2),"accuracy":Fraction(7,10)}
    assert metrics(0,0,0,5)["recall"] is None
    assert metrics(0,0,0,0)["accuracy"] is None
    print("3 checks passed")
