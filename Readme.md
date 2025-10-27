# 🚀 MLOps Intro Project — FastAPI + MLflow + Docker Compose

## 🧠 Overview
This project demonstrates a **complete MLOps workflow** — from model training, versioning, and experiment tracking, to deployment as a prediction API — all containerized with Docker Compose.

Built with:
- 🐍 **Python**
- ⚙️ **FastAPI**
- 📈 **MLflow**
- 🐳 **Docker Compose**
- 🧮 **Scikit-learn**

---

## 🧩 Project Structure
mlops_intro/
├── pipeline/
│ ├── train.py # Model training & logging to MLflow
│ └── predict.py # FastAPI serving predictions
├── models/
│ └── lin_model.pkl # Saved trained model
├── mlruns/ # MLflow experiments and runs
├── requirements.txt # Python dependencies
├── Dockerfile # Base image for the API
└── docker-compose.yml # Multi-container orchestration


---

## ⚙️ Features
- **MLflow Tracking**: Automatically logs model training and predictions.
- **API Deployment**: Exposes a REST endpoint `/predict` using FastAPI.
- **Dockerized Workflow**: One command to run API and MLflow UI.
- **Volume Persistence**: Models and MLflow logs persist between containers.

---

## 🧪 Local Development

### 1️⃣ Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate     # On Windows
source venv/bin/activate  # On Linux/Mac

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Train the model
python pipeline/train.py
    This creates the model file at models/lin_model.pkl.

🐳 Running with Docker Compose
    🔨 Build and run all services
        docker-compose up --build
    🚀 Access the FastAPI at http://localhost:8000/docs
    🚀 Access the MLflow UI at http://localhost:5000

📡 API Usage
Once the containers are running, you can make predictions via:
GET http://localhost:8000/predict?x=3
Response:
{
  "input": 3.0,
  "prediction": <predicted_value>
}

🧠 MLflow Tracking
Every training run and prediction call is logged automatically to MLflow.
You can explore experiments, metrics, and models at:
👉 http://localhost:5000

🧰 Docker Commands Reference
docker-compose build       # Build containers
docker-compose up          # Run all services
docker-compose down        # Stop and remove containers
docker ps                  # List running containers


🧑‍💻 Author
Ehab Shakouka
MLOps Engineer | Machine Learning Developer
📧 Contact: [ehabo.nour@gmail.com]
🌐 GitHub: https://github.com/Ehab09


⭐ Future Improvements
Add CI/CD pipeline using GitHub Actions

Integrate Prefect or Airflow for pipeline orchestration

Enable model versioning and auto-retraining

Add monitoring (Prometheus + Grafana) for API and model performance
