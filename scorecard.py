import json
import sys

def score(report):
    keys = ("true_positive", "false_positive", "true_negative", "false_negative")
    tp, fp, tn, fn = (report[k] for k in keys)
    if any(type(v) is not int or v < 0 for v in (tp, fp, tn, fn)):
        raise ValueError("Expected nonnegative integer counts")
    def ratio(a,b):
        return a/b if b else None
    recall = ratio(tp,tp+fn)
    fpr = ratio(fp,fp+tn)
    return {"accuracy":ratio(tp+tn,tp+fp+tn+fn),"precision":ratio(tp,tp+fp),"recall":recall,"false_positive_rate":fpr,"youden_index":recall-fpr if recall is not None and fpr is not None else None}

if __name__ == "__main__":
    print(json.dumps(score(json.load(sys.stdin)),indent=2))
