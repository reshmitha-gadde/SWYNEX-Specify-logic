import pandas as pd

df = pd.read_csv("practice-data.csv")
required = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

for c in ["reset", "enable", "input_a", "input_b", "expected_output"]:
    if df[c].isna().any() or not df[c].isin([0, 1]).all():
        raise ValueError(f"{c} contains missing or non-binary values")

df["observed_output"] = ((df["reset"] == 0) & (df["enable"] == 1) &
                         (df["input_a"] == 1) & (df["input_b"] == 1)).astype(int)
df["pass_fail"] = (df["observed_output"] == df["expected_output"]).map(
    {True: "PASS", False: "FAIL"})
print(df.to_string(index=False))
print(f"\nPassed: {(df['pass_fail'] == 'PASS').sum()} / {len(df)}")
