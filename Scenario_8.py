import tensorflow as tf


def build_early_stopping():
	"""Return EarlyStopping callback with patience=3 and best weight restore."""
	return tf.keras.callbacks.EarlyStopping(
		monitor="val_loss",
		patience=3,
		restore_best_weights=True,
	)


if __name__ == "__main__":
	callback = build_early_stopping()
	print(callback)
