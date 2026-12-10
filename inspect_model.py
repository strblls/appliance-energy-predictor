
import joblib

model_path = "appliance_energy_model.joblib"

try:
    bundle = joblib.load(model_path)
    model = bundle["model"]
    predictors = bundle["predictors"]
    historical_profile = bundle["historical_profile"]

    print("\nMODEL LOADED SUCCESSFULLY!")

    print("\nBundle type:")
    print(type(bundle))

    print("\nBundle contents:")
    print(bundle.keys())

    print("\nPredictors:")
    print(bundle["predictors"])

    print("\nHistorical profile:")
    print(bundle["historical_profile"])

    print("\nModel type:")
    print(type(bundle["model"]))

except Exception as e:
    print("\nMODEL LOADING FAILED!")
    print(e)

print("\nPrediction Adjustment:")
print(bundle["prediction_adjustment"])

print("\nTarget:")
print(bundle["target"])

sample_input = historical_profile.loc[[(0, 0)]]

sample_input = sample_input[predictors]

prediction = model.predict(sample_input)[0]

prediction = max(0, prediction)

print("\nSample Prediction:")
print(f"{prediction:.2f} Wh")