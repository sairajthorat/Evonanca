
import tensorflow as tf


def build_augmentation_pipeline():
	"""Return a Keras Sequential augmentation pipeline."""
	return tf.keras.Sequential(
		[
			tf.keras.layers.RandomRotation(0.20),
			tf.keras.layers.RandomFlip("horizontal"),
			tf.keras.layers.RandomZoom(0.20),
		],
		name="augmentation",
	)


if __name__ == "__main__":
	pipeline = build_augmentation_pipeline()
	print(pipeline)
