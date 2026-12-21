# Matrix Fermat equations

## Status (2026-12-20)

The original question is resolved: there exist symmetric, entrywise strictly positive, positive-definite integer 3-by-3 matrices X,Y,Z with X^3+Y^3=Z^3.

In the February 2, 2026 exploration, the entry bound 7 was excluded by exact search. The December 15 research notes reduced commuting solutions in dimension 3 to totally positive Fermat triples in totally real cubic algebras.

Claude reported the following example on December 20, independently verified by ChatGPT using exact integer arithmetic:

    X = [[4105,6872,6379],[6872,16378,13247],[6379,13247,17851]]
    Y = [[3147,5412,5424],[5412,12519,11580],[5424,11580,13599]]
    Z = [[4662,7881,7437],[7881,18648,15540],[7437,15540,20313]]

The leading minors are respectively (4105,20007306,131748884235), (3147,10107549,26999586387), (4662,24826815,168701386743). All are positive, establishing positive definiteness. The matrices commute pairwise and with A=[[1,1,2],[1,2,5],[2,5,2]].

Run `python3 verify.py` to check the identity, minors, positivity and commutation. The reported conic construction in the totally real discriminant-8745 field is a lead for further documentation; the explicit witness is independent of that construction.

## Directions

- Find genuinely noncommuting positive-definite examples or prove obstructions.
- Explore other matrix sizes and exponents.
- Classify commuting solutions via totally real Fermat points and rational symmetric realizations.
- Establish literature priority before publication.

This is a research record, not a priority claim.
