
def weighted_accuracy(y_true, y_pred, weight_class_0=1.0, weight_class_1=2.0):
	if len(y_true) != len(y_pred):
		raise ValueError("y_true and y_pred must have the same length")

	correct_weighted = 0.0
	total_weight = 0.0

	for true_label, pred_label in zip(y_true, y_pred):
		if true_label not in (0, 1):
			raise ValueError("weighted_accuracy supports only class labels 0 and 1")

		weight = weight_class_0 if true_label == 0 else weight_class_1
		total_weight += weight
		if pred_label == true_label:
			correct_weighted += weight

	if total_weight == 0:
		return 0.0

	return correct_weighted / total_weight


if __name__ == "__main__":
	y_true = [0, 1, 1, 0, 1]
	y_pred = [0, 1, 0, 0, 1]
	print(weighted_accuracy(y_true, y_pred))
