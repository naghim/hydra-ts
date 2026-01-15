
from hydra import Hydra, SparseScaler
from sklearn.linear_model import RidgeClassifierCV
import arff
import numpy as np
import torch
import os

def load_arff_data(arff_path):
	with open(arff_path, 'r') as f:
		dataset = arff.load(f)
	data = np.array(dataset['data'])
	# Last column is label, rest are features
	X = np.array([row[:-1] for row in data], dtype=np.float32)
	y = np.array([row[-1] for row in data])
	# Reshape to (num_examples, 1, length)
	X = X.reshape((X.shape[0], 1, X.shape[1]))
	return torch.from_numpy(X), y

# Example: change these paths as needed
train_arff = os.path.join('datasets', 'Univariate', 'Beef', 'Beef_TRAIN.arff')
test_arff = os.path.join('datasets', 'Univariate', 'Beef', 'Beef_TEST.arff')

X_training, Y_training = load_arff_data(train_arff)
X_test, Y_test = load_arff_data(test_arff)

transform = Hydra(X_training.shape[-1])

X_training_transform = transform(X_training)
X_test_transform = transform(X_test)

scaler = SparseScaler()

X_training_transform = scaler.fit_transform(X_training_transform)
X_test_transform = scaler.transform(X_test_transform)

classifier = RidgeClassifierCV(alphas = np.logspace(-3, 3, 10))
classifier.fit(X_training_transform, Y_training)

predictions = classifier.predict(X_test_transform)

print("Test accuracy:", np.mean(predictions == Y_test))
 