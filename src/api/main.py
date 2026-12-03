import joblib 
from fastapi import FastAPI, HTTPException
from pathlib import Path
import numpy as np 

from pydantic import BaseModel

MODEL_PATH = Path(__file__).resolve().parent / "models" / "model.joblib"
try:
    model = joblib.load(MODEL_PATH)
except FileNotFoundError:
    raise RuntimeError(f"Model file not found at {MODEL_PATH}. \
                        Please ensure the model is trained and saved correctly.")
except Exception as e:
    raise RuntimeError(f"An error occurred while loading the model: {e}")

app = FastAPI(
    title="Iris Prediction API",
    description="A simple API to predict Iris species based on sepal and petal measurements.",
    version="1.0.0",
)

class IrisFeatures(BaseModel):
    petal_length: float
    petal_width: float
    model_config = {
        "json_schema_extra":{
            "examples": [
                {
                    "petal_length":1.4,
                    "petal_width":0.2
                }
            ]
        }
    }
@app.post("/predict")
def predict(features: IrisFeatures):
    """
    Predict the Iris species based on petal length and width.

    Args:
        features (IrisFeatures): A Pydantic model containing petal length and width.

    Returns:
        dict: A dictionary containing the predicted species.
    """
    try:
        # Prepare the input data for prediction
        input_data = np.array([[features.petal_length, features.petal_width]])
        # Make the prediction using the loaded model
        prediction = model.predict(input_data)
        predictions_probabilities = model.predict_proba(input_data)
        # Return the prediction as a dictionary
        return {"predicted_species": int(prediction[0]), "probabilities": predictions_probabilities[0].tolist()}
    except HTTPException as e:
        raise HTTPException(status_code=500, detail=e.detail)
    
