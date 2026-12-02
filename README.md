# Airbnb MLOps

Учебный проект по курсу ML/DLOps на основе данных Inside Airbnb.

Пилотный ноутбук `01_read_data.ipynb` читает данные из S3.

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

1. Откройте `01_read_data.ipynb` в VS Code.
2. Выберите Python-интерпретатор из `.venv`.
3. Последовательно выполните ячейки ноутбука.
