from fastapi import FastAPI
import joblib
import numpy as np
import mlflow
import mlflow.sklearn

# إعداد MLflow أولاً
mlflow.set_tracking_uri("file:///app/mlruns/mlruns")
mlflow.set_experiment("prediction_logs")

# إنشاء تطبيق FastAPI
app = FastAPI(title="MLflow Deployment API")

# تحميل النموذج
model = joblib.load("/app/models/lin_model.pkl")

@app.get("/predict")
def predict(x: float):
    y_pred = model.predict(np.array([[x]]))[0]

    # تسجيل العملية في MLflow
    with mlflow.start_run():
        mlflow.log_param("input_x", x)
        mlflow.log_metric("prediction_y", float(y_pred))
    
    return {"input": x, "prediction": y_pred}
