import pandas as pd
import re
from typing import List, Dict

def save_to_excel(data: dict, filename: str):
    filename = clean_filename(filename)
    try:
        if not data:
            raise ValueError("Данные пустые.")

        required = {"position", "name", "rating", "website"}
        missing = required - data.keys()

        if missing:
            raise KeyError(f"Отсутствуют ключи: {missing}")

        df = pd.DataFrame([data])  
        df.columns = ["Позиция", "Название", "Рейтинг", "Сайт"]

        df.to_excel(filename, index=False, engine="openpyxl")
        print(f"Файл сохранён: {filename}")

    except Exception as e:
        print(f"Ошибка при сохранении в Excel: {e}")


def clean_filename(name: str):
    return re.sub(r'[\\/*?:"<>|]', "", name)


