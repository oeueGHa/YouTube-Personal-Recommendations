🇬🇧 [English version](#english)

# Персональные Рекоммендации для YouTube

Браузерное расширение с персональными рекомендациями видео YouTube на основе локального набора данных и обратной связи пользователя.

### Возможности
- Персональные рекомендации видео.
- Система Like / Dislike.
- Исключение просмотренных видео.
- Профили рекомендаций.
- Система оценки интересов пользователя.

### Технологии
Python, Flask, JavaScript, HTML, CSS, Chrome Extension Manifest V3, YouTube Data API v3.

### Запуск

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Загрузите расширение в браузере:
1. Откройте `chrome://extensions/`.
2. Включите Режим разработчика.
3. Нажмите Load unpacked.
4. Выберите папку `extension/`.

Для работы расширения сервер Flask должен быть запущен. Файл `.env` с `YOUTUBE_API_KEY` нужен только для сбора видео через `main.py`, но не для работы `server.py` с существующим набором данных.

### Статус проекта

Проект находится в разработке, базовая функциональность реализована.

---

## English

### Features
- Personalized video recommendations.
- Like / Dislike feedback system.
- Watched videos exclusion.
- Recommendation profiles.
- User interest scoring system.

### Technologies
Python, Flask, JavaScript, HTML, CSS, Chrome Extension Manifest V3, YouTube Data API v3.

### Running

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Load the extension in your browser:
1. Open `chrome://extensions/`.
2. Enable Developer Mode.
3. Click Load unpacked.
4. Select the `extension/` folder.

The Flask backend must be running for the extension to work. The `.env` file with `YOUTUBE_API_KEY` is only required for collecting videos via `main.py`, not for serving the existing dataset through `server.py`.

### Project Status

The project is under development, basic functionality is implemented.
