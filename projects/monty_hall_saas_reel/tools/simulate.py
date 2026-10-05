"""1000 Monty Hall games, fixed seed. Writes audio/../sim.json with running tallies."""
import json, random
from pathlib import Path
random.seed(2026)
stay=switch=0; hist=[]
for g in range(1000):
    car=random.randrange(3); pick=random.randrange(3)
    opened=random.choice([d for d in range(3) if d!=pick and d!=car])
    other=[d for d in range(3) if d not in (pick,opened)][0]
    stay+=pick==car; switch+=other==car; hist.append((stay,switch))
Path(__file__).resolve().parent.parent.joinpath('sim.json').write_text(json.dumps({'seed':2026,'stay':stay,'switch':switch,'hist':hist}))
print(stay,switch)
