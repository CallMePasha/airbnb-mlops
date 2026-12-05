# Airbnb MLOps

Учебный проект по курсу ML/DLOps на основе данных Inside Airbnb.

Ноутбук `notebooks/01_read_data.ipynb` читает данные из S3.
В `notebooks/01_training.ipynb` обучается модель для предсказания цены жилья.
В `notebooks/02_pipeline.ipynb` создаётся и сохраняется Pipeline.

## Структура проекта

```text
notebooks/
  01_read_data.ipynb - чтение данных из S3
  01_training.ipynb  - обучение модели
  02_pipeline.ipynb  - обучение и сохранение Pipeline
src/
  train.py           - пайплайн обучения
.dockerignore        - исключения для Docker
.env.example         - шаблон переменных окружения
.gitignore           - исключения Git
compose.yaml         - запуск контейнера обучения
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
