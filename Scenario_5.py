
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV


def run_grid_search():
	data = load_iris()
	X, y = data.data, data.target

	param_grid = {
		"max_depth": [3, 5, 7],
		"n_estimators": [50, 100],
	}

	model = RandomForestClassifier(random_state=42)
	search = GridSearchCV(model, param_grid=param_grid, cv=5, n_jobs=-1)
	search.fit(X, y)
	return search


if __name__ == "__main__":
	grid = run_grid_search()
	print("Best params:", grid.best_params_)
	print("Best score:", grid.best_score_)
