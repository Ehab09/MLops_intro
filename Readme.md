# 🚀 MLOps Intro Project — FastAPI + MLflow + Docker Compose

## 🧩 Overview
This project demonstrates a **complete MLOps workflow** — from model training, versioning, and experiment tracking to deployment as a prediction API, all containerized with Docker Compose.

Built with:
- 🐍 **Python**
- ⚡ **FastAPI**
- 📈 **MLflow**
- 🐳 **Docker Compose**
- 🔢 **Scikit-learn**

---

## 🏗️ Project Structure
```
mlops_intro/
├── pipeline/
│   ├── train.py              # Model training & logging to MLflow
│   ├── predict.py            # FastAPI serving predictions
├── models/
│   └── lin_model.pkl         # Saved trained model
├── mlruns/                   # MLflow experiments and runs
├── requirements.txt          # Python dependencies
├── Dockerfile                # Base image for the API
└── docker-compose.yml        # Multi-container orchestration
```

---

## ⚙️ Features
- **MLflow Tracking**: Automatically logs model training and metrics.
- **API Deployment**: FastAPI endpoint `/predict`.
- **Dockerized Workflow**: One command to run API + MLflow.
- **Volume Persistence**: Logs and models persist across containers.

---

## 🧠 Local Development

### 1. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Linux/Mac
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Train the model
```bash
python pipeline/train.py
```

---

## 🐳 Running with Docker Compose
```bash
docker-compose up --build
```

**Access services:**
- FastAPI → [http://localhost:8000/docs](http://localhost:8000/docs)
- MLflow UI → [http://localhost:5000](http://localhost:5000)

**Example Prediction:**
```bash
GET http://localhost:8000/predict?x=3
# Response: { "input": 3.0, "prediction": 3.9 }
```

---

## 📊 MLflow Tracking
Each training run and prediction call is automatically logged to MLflow.

---

## 🧰 Docker Commands
```bash
docker-compose up --build     # Build and start containers
docker-compose down           # Stop and remove containers
docker ps                     # List running containers
```

---

## 👨‍💻 Author
**Ehab Shakooka** — MLOps Engineer  
📧 Email: ehabo.nour@gmail.com  
🌐 GitHub: [Ehab09](https://github.com/Ehab09)

---

## 🚀 Future Improvements
- Add CI/CD with GitHub Actions  
- Integrate Airflow or Prefect for orchestration  
- Enable model versioning and auto-retraining  
- Add monitoring (Prometheus + Grafana)

---

## 🧩 License
MIT License © 2025 Ehab Shakooka
Update README formatting


