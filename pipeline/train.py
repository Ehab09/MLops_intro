import mlflow
import mlflow.sklearn
from sklearn.linear_model import LinearRegression
import numpy as np
import os
import joblib

print("🚀 Starting training...")

# بيانات بسيطة للتجربة
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 6, 8, 10])

# تفعيل تتبع MLflow (اختياري)
mlflow.set_tracking_uri("file:///app/mlruns")
mlflow.set_experiment("simple_linear_model")

with mlflow.start_run():
    model = LinearRegression()
    model.fit(X, y)
    print("✅ Model trained successfully.")

    # إنشاء مجلد models إذا لم يكن موجوداً
    os.makedirs("models", exist_ok=True)

    # حفظ النموذج
    joblib.dump(model, "models/lin_model.pkl")
    print("💾 Model saved to models/lin_model.pkl")

    # تسجيل النموذج في MLflow (اختياري)
    mlflow.sklearn.log_model(model, "linear_model")

print("🏁 Training completed.")
