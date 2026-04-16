import re
import pandas as pd


def preprocess_text_column(df, column_name):
	cleaned = (
		df[column_name]
		.astype(str)
		.str.lower()
		.str.replace(r"[^a-z0-9\s]", "", regex=True)
		.str.split()
	)
	return df.assign(tokens=cleaned)


if __name__ == "__main__":
	data = {"text": ["Hello, World!", "Python@AI #rocks", "Clean-text? Yes!"]}
	df = pd.DataFrame(data)
	print(preprocess_text_column(df, "text"))
