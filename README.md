# Запуск проекта

## Требования
- Python 3.11+

## Установка
```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
```

## Запуск API (FastAPI)
```bash
python main.py
```
API будет доступен на `http://localhost:8000`. Документация — `http://localhost:8000/docs`.

## Запуск Streamlit
В другом терминале (с активированным venv):
```bash
streamlit run streamlit_app.py
```
Страница откроется на `http://localhost:8501`.

## Переменные окружения (опционально)
Создайте `.env` в корне:
```
SECRET_KEY=замените-на-секрет
DATABASE_URL=sqlite:///./app.db
ACCESS_TOKEN_TTL_MINUTES=60
```
