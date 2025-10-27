import mlflow
import mlflow.sklearn
from sklearn.linear_model import LinearRegression
import numpy as np

print("🚀 Starting MLflow experiment...")

# بيانات بسيطة للتجربة
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 6, 8, 10])

# تفعيل التتبع المحلي
mlflow.set_tracking_uri("file:///app/mlruns")
mlflow.set_experiment("simple_linear_model")

with mlflow.start_run():
    model = LinearRegression()
    model.fit(X, y)

    # تسجيل معامل الانحدار
    mlflow.log_param("coef", model.coef_[0])
    mlflow.log_param("intercept", model.intercept_)
    mlflow.log_metric("score", model.score(X, y))

    # حفظ النموذج
    mlflow.sklearn.log_model(model, "model")

print("✅ Run finished. Check /app/mlruns inside container.")
