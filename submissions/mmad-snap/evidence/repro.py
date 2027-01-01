from difflib import get_close_matches, SequenceMatcher
opts=["Yes.","No."]
for r in ["The object is a nail.","banana","No"]:
    print(r, get_close_matches(r,opts,n=1,cutoff=0.0), [round(SequenceMatcher(None,r,o).ratio(),3) for o in opts])
