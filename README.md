# DocumentFlow — система автоматизации делопроизводства

Учебный проект по дисциплине «Проектная деятельность в ИТ». Проект соответствует варианту **К–Л: информационная система «Делопроизводство»**.

## Возможности MVP
- реестр входящих, исходящих и внутренних документов;
- создание и просмотр карточек документов;
- регистрационные номера;
- статусы документов;
- создание поручений и назначение исполнителя;
- изменение статуса поручения;
- фильтрация и поиск по документам через API.

> Это учебный прототип. Перед использованием в реальной организации необходимо добавить полноценную аутентификацию, ролевую авторизацию, аудит, защищённое файловое хранилище, резервное копирование и проверку требований ИБ.

## Стек
- Backend: Python 3.12, Django, Django REST Framework
- Frontend: React, TypeScript, Vite
- Database: PostgreSQL (Docker Compose)
- API: REST/JSON

## Запуск
Требуется Docker и Docker Compose.

1. Скопируйте `.env.example` в `.env`.
2. Выполните:

```bash
docker compose up --build
```

3. Откройте интерфейс: http://localhost:5173
4. API: http://localhost:8000/api/documents/
5. Панель администратора: http://localhost:8000/admin/

Для первого запуска создайте администратора:

```bash
docker compose exec backend python manage.py createsuperuser
```

## Локальный запуск без Docker
Backend:

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

При локальном запуске backend использует SQLite, если переменные PostgreSQL не заданы.

## Структура
```text
backend/       Django REST API и модели
frontend/      React-интерфейс
docs/          описание проекта и диаграммы Mermaid
docker-compose.yml
.env.example
```

## Репозиторий
После создания публичного репозитория GitHub вставьте его URL в отчёт и в этот раздел.

## План развития
1. Подключить вход пользователей и RBAC.
2. Добавить загрузку файлов и версионность.
3. Реализовать согласование и уведомления.
4. Добавить журнал аудита и отчёты.
5. Настроить CI, тестирование и резервное копирование.
