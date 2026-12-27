"""Monte Carlo probability checked against exact theory."""
import random, math
from math import comb
random.seed(42)
def dice_sim(trials=60000):
    counts={s:0 for s in range(2,13)}
    for _ in range(trials): counts[random.randint(1,6)+random.randint(1,6)]+=1
    exact={s:(6-abs(s-7))/36 for s in range(2,13)}
    return counts,exact
def birthday_exact(n): 
    p=1.0
    for i in range(n): p*=(365-i)/365
    return 1-p
def birthday_sim(n,trials=20000):
    hits=sum(len({random.randint(1,365) for _ in range(n)})<n for _ in range(trials))
    return hits/trials
def hypergeometric(N,K,n,k):
    return comb(K,k)*comb(N-K,n-k)/comb(N,n)
def expected_value(outcomes):  # list of (value, probability)
    return sum(v*p for v,p in outcomes)

if __name__=="__main__":
    counts,exact=dice_sim()
    print("Two-dice sums: simulated% vs exact%")
    for s in range(2,13): print(f"  {s:2d}: {counts[s]/sum(counts.values())*100:5.2f}% vs {exact[s]*100:5.2f}%")
    for n in [10,23,50]: print(f"Birthday n={n}: exact {birthday_exact(n):.3f}, simulated {birthday_sim(n):.3f}")
    print("P(exactly 2 aces in 5 cards) =",round(hypergeometric(52,4,5,2),5))
    print("EV of fair die:",round(expected_value([(i,1/6) for i in range(1,7)]),4))
    coins=[random.choice("HT") for _ in range(10000)]
    print("10000 coin flips: heads",coins.count("H"),"tails",coins.count("T"))
