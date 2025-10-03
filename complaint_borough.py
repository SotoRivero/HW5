import argparse
import sys 
import pandas as pd 



p = argparse.ArgumentParser()
p.add_argument("-i", required=True, help="input CSV") 
p.add_argument("-s", required=True, help="start YYYY-MM-DD")
p.add_argument("-e", required=True, help="end YYYY-MM-DD") 

a = p.parse_args() 

df = pd.read_csv(a.i, parse_dates=["Created Date"])
mask = df["Created Date"].between(pd.to_datetime(a.s), pd.to_datetime(a.e), inclusive="both")
out = (df.loc[mask, ["Complaint Type", "Borough"]]
	.dropna()
	.groupby(["Complaint Type", "Borough"])
	.size()
	.reset_index(name="count")
	.sort_values(["Complaint Type", "Borough"]))
(out.to_csv(a.o, index=False) if a.o else out.to_csv(sys.stdout, index=False))
