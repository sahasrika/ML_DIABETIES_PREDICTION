# Diabetes Risk Assessment Application
20-08-2026

A web application that predicts diabetes risk based on various health parameters using machine learning.

## Project Structure

```
ML_PREDICTION_MODEL/
├── BACKEND/
│   ├── model/
│   │   └── diabetes_model.pkl
│   ├── static/
│   │   └── css/
│   │       └── styles.css
│   ├── templates/
│   │   └── index.html
│   ├── app.py
│   ├── train_model.py
│   ├── requirements.txt
│   ├── Procfile
│   └── .env
└── UI_FRONTEND/
    └── (development files)
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Local Development Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd ML_PREDICTION_MODEL
```

2. Install dependencies:
```bash
cd BACKEND
pip install -r requirements.txt
```

3. Train the model:
```bash
python train_model.py
```

4. Run the application:
```bash
python app.py
```

## Deployment Instructions

### Heroku Deployment

1. Install Heroku CLI and login:
```bash
heroku login
```

2. Create a new Heroku app:
```bash
heroku create your-app-name
```

3. Push to Heroku:
```bash
git push heroku main
```

### Manual Server Deployment

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Run with Gunicorn:
```bash
gunicorn app: app
```

## Environment Variables

- `FLASK_ENV`: Set to 'production' for deployment
- `FLASK_DEBUG`: Set to 'False' in production
- `PORT`: Application port (default: 5000)

## Security Considerations

1. Ensure DEBUG mode is disabled in production
2. Use HTTPS in production
3. Implement rate limiting for API endpoints
4. Regular security updates for dependencies

## Maintenance

1. Regularly update dependencies
2. Monitor application logs
3. Back up model files
4. Update the model periodically with new data

## Support

For issues and support, please create an issue in the repository.
