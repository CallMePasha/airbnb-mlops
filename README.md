# Airbnb MLOps

Учебный проект по курсу ML/DLOps на основе данных Inside Airbnb.
Задача - предсказать цену жилья по его характеристикам.

## Структура проекта

```text
.github/workflows/
  tests.yml          - автоматический запуск тестов
notebooks/
  01_read_data.ipynb - чтение данных из S3
  01_training.ipynb  - обучение модели
  02_pipeline.ipynb  - обучение и сохранение Pipeline
  03_mlflow.ipynb    - эксперименты с MLflow
src/
  api.py             - API для предсказаний
  app.py             - анализ предсказаний
  train.py           - пайплайн обучения
tests/               - тесты проекта
.dockerignore        - исключения для Docker
.env.example         - шаблон переменных окружения
.gitignore           - исключения Git
compose.yaml         - запуск обучения и API
Dockerfile.api       - образ для API
Dockerfile.train     - образ для обучения
pyproject.toml       - зависимости проекта
requirements.txt     - зависимости для pip
uv.lock              - зафиксированные зависимости uv
README.md            - описание проекта
```

## Используемое окружение

- Python 3.11
- VS Code
- Git Bash (терминал)
- uv

## Установка

Клонируйте репозиторий и перейдите в его директорию:

```bash
git clone https://github.com/CallMePasha/airbnb-mlops.git
cd airbnb-mlops
```

### Установка зависимостей

#### Вариант 1. uv

Установите менеджер зависимостей `uv`:

```bash
pip install uv
```

Из корневой директории проекта выполните команду. `uv` автоматически создаст виртуальное окружение и установит зависимости:

```bash
uv sync
```

#### Вариант 2. requirements.txt

Создайте и активируйте виртуальное окружение Python 3.11, затем установите зависимости:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
```

Команда активации приведена для Git Bash в Windows. В Linux и macOS используйте `source .venv/bin/activate`.

### Настройка S3

Создайте файл `.env` на основе шаблона `.env.example` и заполните переменные:

```bash
cp .env.example .env
```

Переменные: `KEY_ID`, `ACCESS_KEY`, `S3_ENDPOINT_URL`, `S3_REGION`, `S3_BUCKET` и `S3_KEY`.

## Данные

Источник: Inside Airbnb. CSV-файл загружается из S3-совместимого хранилища Yandex Cloud.

## Запуск ноутбуков

1. Откройте ноутбук из папки `notebooks` в VS Code.
2. Выберите Python-интерпретатор из `.venv`.
3. Последовательно выполните ячейки ноутбука.

## Запуск обучения в Docker

Запустите Docker, затем выполните из корня проекта:

```bash
docker compose up --build train
```

Контейнер обучит модель, сохранит её в `artifacts/model.pkl` и завершит работу.

## Запуск API

```bash
docker compose up --build
```

После обучения запустится API. Пример запроса в Git Bash:

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"latitude":51.43411,"longitude":-0.16102,"accommodates":2,"bathrooms":1,"bedrooms":1,"beds":1,"minimum_nights":1,"neighbourhood_cleansed":"Wandsworth","property_type":"Entire serviced apartment","room_type":"Entire home/apt"}'
```

## Запуск тестов

```bash
pytest
```

## Анализ предсказаний

```bash
streamlit run src/app.py
```

Загрузите один или два CSV со столбцом `prediction`.
Локальные CSV с предсказаниями хранятся в папке `data/`.
