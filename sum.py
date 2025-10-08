

from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier, export_text

iris = load_iris()
X, y = iris.data, iris.target

model = DecisionTreeClassifier()

model.fit(X, y)
predictions = model.predict(X[:5])
print("Predictions for first 5 samples:", predictions)
print("Actual labels:", y[:5])
tree_rules = export_text(model, feature_names=iris.feature_names)
print("\nDecision Tree Rules:\n")
print(tree_rules)
