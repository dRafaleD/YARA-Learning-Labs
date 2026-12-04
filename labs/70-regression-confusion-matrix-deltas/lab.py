def matrix(labels,outcomes):
    if set(labels)!=set(outcomes):
        raise ValueError("unaligned corpus")
    result=dict(tp=0,tn=0,fp=0,fn=0)
    for key,truth in labels.items():
        predicted=outcomes[key]
        if type(truth) is not bool or type(predicted) is not bool:
            raise ValueError("Boolean values required")
        result["tp" if truth and predicted else "fn" if truth else "fp" if predicted else "tn"]+=1
    return result

if __name__=="__main__":
    assert matrix({"a":True,"b":False},{"a":False,"b":True})==dict(tp=0,tn=0,fp=1,fn=1)
    assert matrix({}, {})==dict(tp=0,tn=0,fp=0,fn=0)
    assert matrix({"a":True},{"a":True})["tp"]==1
    print("3 checks passed")
