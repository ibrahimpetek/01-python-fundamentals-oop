models = ["linear_regression", "random_forest", "xgboost"]

for idx, model in enumerate(models):
    print(f"{idx}: {model}")


for step, model in enumerate(models, start=1):
    print(f"Adım {step} -> {model}")    



features = ["age", "income", "credit_score"]
importances = [0.22, 0.48, 0.30]

for feature, score in zip(features, importances):
    print(f"{feature}: {score:.0%}")