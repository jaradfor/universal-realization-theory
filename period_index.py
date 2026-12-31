"""Cross-check the preprint's factorial formula against truncated binomial denominators."""
import argparse
from math import gcd,lcm
from fractions import Fraction

def bounds(n,dimension):
    """Yield (stage, formula, least denominator clearing every coefficient)."""
    if n<1 or dimension<3:
        raise ValueError("Use a positive period and dimension at least three.")
    value=denominator=1
    coefficient=Fraction(1)
    for j in range(1,(dimension-1)//2+1):
        value*=n
        rest=j
        while (part:=gcd(n,rest))>1:
            value*=part
            rest//=part
        coefficient*=Fraction(1-n*(j-1),n*j)
        denominator=lcm(denominator,coefficient.denominator)
        yield j,value,denominator

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("period",type=int)
    parser.add_argument("dimension",type=int)
    args=parser.parse_args()
    print("m   formula   binomial denominator")
    for j,value,denom in bounds(args.period,args.dimension):
        print(j,value,denom,sep="   ")
        if value!=denom:
            raise SystemExit("The two calculations disagree.")
