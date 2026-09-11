import os

folders = [
    "Rain_Alert_Application/src",
    "Rain_Alert_Application/tests",
    "Rain_Alert_Application/logs",
    "Rain_Alert_Application/data"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

files = [
    "Rain_Alert_Application/src/app.py",
    "Rain_Alert_Application/src/weather.py",
    "Rain_Alert_Application/src/notification.py",
    "Rain_Alert_Application/src/config.py",
    "Rain_Alert_Application/src/logger.py",
    "Rain_Alert_Application/tests/test_weather.py",
    "Rain_Alert_Application/tests/test_notification.py",
    "Rain_Alert_Application/.env",
    "Rain_Alert_Application/.gitignore",
    "Rain_Alert_Application/requirements.txt",
    "Rain_Alert_Application/Dockerfile",
    "Rain_Alert_Application/docker-compose.yml",
    "Rain_Alert_Application/README.md",
    "Rain_Alert_Application/logs/app.log",
    "Rain_Alert_Application/data/weather_data.json"
]

for file in files:
    open(file, "a").close()

print("Project structure created successfully!")