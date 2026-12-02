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
.env.example         - шаблон переменных окружения
.gitignore           - исключения Git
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

### Вариант 1. uv

Установите менеджер зависимостей `uv`:

```bash
pip install uv
```

Из корневой директории проекта выполните:

```bash
uv sync
```

### Вариант 2. requirements.txt

Создайте и активируйте виртуальное окружение Python 3.11, затем установите зависимости:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
```

Команда активации приведена для Git Bash в Windows. В Linux и macOS используйте `source .venv/bin/activate`.

### Настройка S3

Создайте файл `.env` на основе шаблона `.env.example` и заполните переменные `KEY_ID` и `ACCESS_KEY`:

```bash
cp .env.example .env
```

## Данные

Источник: Inside Airbnb. CSV-файл загружается из S3-совместимого хранилища Yandex Cloud.

## Запуск

1. Откройте ноутбук из папки `notebooks` в VS Code.
2. Выберите Python-интерпретатор из `.venv`.
3. Последовательно выполните ячейки ноутбука.
