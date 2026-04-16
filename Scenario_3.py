import pandas as pd


def fill_missing_income(df, skew_threshold=0.5):
	income = df["income"]
	skew_value = income.skew()

	if abs(skew_value) <= skew_threshold:
		fill_value = income.median()
	else:
		fill_value = income.mode(dropna=True).iloc[0]

	return df.assign(income=income.fillna(fill_value))


if __name__ == "__main__":
	data = {
		"name": ["A", "B", "C", "D", "E"],
		"income": [50000, None, 52000, None, 51000],
	}
	df = pd.DataFrame(data)
	print(fill_missing_income(df))