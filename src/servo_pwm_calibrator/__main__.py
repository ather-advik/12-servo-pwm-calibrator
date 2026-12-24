import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Map bounded servo angle linearly to pulse width with explicit calibration endpoints.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
