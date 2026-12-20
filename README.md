# DocumentFlow — учебная система автоматизации делопроизводства

**Дисциплина:** «Проектная деятельность в ИТ»  
**Тема:** информационная система «Делопроизводство»  
**Тип решения:** учебный MVP (минимально жизнеспособный прототип)

DocumentFlow предназначен для демонстрации базового электронного учёта входящих, исходящих и внутренних документов. Проект включает REST API на Django REST Framework, веб-интерфейс на React/TypeScript и конфигурацию Docker Compose.

> **Статус и ограничения.** В текущем MVP реализованы создание и просмотр карточек документов, автоматическое формирование регистрационного номера, поиск, а также серверные модели и API поручений. Отдельный экран управления поручениями, полноценная аутентификация и ролевая авторизация, загрузка файлов, согласование, уведомления и аудит пока не реализованы. Не используйте демонстрационную конфигурацию для реальных служебных или персональных документов.

## Содержание

- [Возможности MVP](#возможности-mvp)
- [Технологический стек](#технологический-стек)
- [Архитектура](#архитектура)
- [Диаграммы проектирования](#диаграммы-проектирования)
- [Структура репозитория](#структура-репозитория)
- [Запуск через Docker](#запуск-через-docker)
- [Локальный запуск](#локальный-запуск-без-docker)
- [API](#основные-api-маршруты)
- [Тестирование](#тестирование)
- [Модель данных и ограничения](#модель-данных-и-ограничения)
- [План развития](#план-развития)

## Возможности MVP

| Возможность | Состояние |
|---|---|
| Создание карточек входящих, исходящих и внутренних документов | Реализовано |
| Автоматическая генерация регистрационного номера `DF-...` | Реализовано |
| Просмотр списка документов | Реализовано |
| Поиск по номеру, теме и автору | Реализовано |
| Серверная модель поручений и REST API | Реализовано |
| Отдельный пользовательский экран поручений | Не реализовано |
| Полноценная аутентификация и RBAC | Не реализовано |
| Загрузка и версионирование файлов | Не реализовано |
| Согласование, уведомления и аудит | План развития |


<img width="938" height="656" alt="image" src="https://github.com/user-attachments/assets/e7e6b933-bd33-47ce-af2a-22ca85b24275" />

## Технологический стек

| Уровень | Технология | Назначение |
|---|---|---|
| Frontend | React, TypeScript, Vite | Клиентский интерфейс |
| Backend | Python, Django, Django REST Framework | REST API и бизнес-логика |
| ORM | Django ORM | Работа с моделями данных |
| БД | PostgreSQL 16 в Docker; SQLite для локального упрощённого запуска | Хранение карточек и поручений |
| Контейнеризация | Docker Compose | Совместный запуск сервисов |

## Архитектура
<img width="825" height="413" alt="image" src="https://github.com/user-attachments/assets/88328198-0224-4714-8967-e3d804fe9f4c" />

![Архитектура DocumentFlow](docs/diagrams/architecture.png)

Пользователь работает через браузер. React-клиент обращается к Django REST API по HTTP с JSON-данными. Сервер проверяет входные данные, выполняет операции через Django ORM и сохраняет сведения в PostgreSQL. Выделенное файловое хранилище показано как целевой компонент развития: в текущем MVP загрузка вложений не реализована.

## Диаграммы проектирования

Диаграммы приведены в Mermaid-формате (исходники `.mmd` находятся в `docs/diagrams/`) и продублированы PNG для просмотра в Word и графических просмотрщиках.

### 1. Бизнес-процесс обработки входящего документа

![Бизнес-процесс](docs/diagrams/business-process.png)

```mermaid
flowchart TD
    A([Поступление документа]) --> B[Проверка реквизитов секретарём]
    B --> C{Данные корректны?}
    C -- Нет --> D[Запрос уточнений]
    D --> B
    C -- Да --> E[Регистрация документа]
    E --> F[Резолюция руководителя]
    F --> G[Назначение исполнителя и срока]
    G --> H[Исполнение поручения]
    H --> I[Проверка результата]
    I --> J{Результат принят?}
    J -- Нет --> K[Возврат на доработку]
    K --> H
    J -- Да --> L[Закрытие и архивирование]
```

### 2. Диаграмма классов (проектная модель)

![Диаграмма классов](docs/diagrams/class-diagram.png)

```mermaid
classDiagram
    class Document {
      +int id
      +string reg_number
      +date doc_date
      +string kind
      +string subject
      +string status
      +register()
      +archive()
    }
    class Task {
      +int id
      +string title
      +string assignee
      +date due_date
      +string status
      +assign()
      +complete()
    }
    class User {
      +int id
      +string full_name
      +string email
    }
    class DocumentFile {
      +int id
      +string file_name
      +int version
    }
    class Approval {
      +int id
      +string stage
      +string decision
    }
    Document "1" --> "0..*" Task
    Document "1" --> "0..*" DocumentFile
    Document "1" --> "0..*" Approval
    User "1" --> "0..*" Task
```

Диаграмма классов описывает целевую модель предметной области. Не все перечисленные классы уже представлены отдельными Django-моделями в текущем MVP.

### 3. Модель данных (ER)

![Модель данных](docs/diagrams/data-model.png)

```mermaid
erDiagram
    DEPARTMENT ||--o{ USER : includes
    USER ||--o{ DOCUMENT : creates
    DOCUMENT ||--o{ DOCUMENT_FILE : contains
    DOCUMENT ||--o{ TASK : generates
    DOCUMENT ||--o{ APPROVAL : requires
    USER ||--o{ TASK : performs
    USER ||--o{ AUDIT_EVENT : creates
    DOCUMENT ||--o{ AUDIT_EVENT : records
    USER ||--o{ NOTIFICATION : receives
```

ER-модель является расширенной проектной схемой. В реальном MVP фактически реализованы модели `Document` и `Task`; остальные сущности показаны как направления дальнейшего развития.

### 4. Жизненный цикл документа

![Жизненный цикл](docs/diagrams/document-lifecycle.png)

```mermaid
stateDiagram-v2
    [*] --> Черновик
    Черновик --> Зарегистрирован: регистрация
    Зарегистрирован --> НаИсполнении: резолюция
    НаИсполнении --> НаКонтроле: результат отправлен
    НаКонтроле --> НаИсполнении: возврат на доработку
    НаКонтроле --> ВАрхиве: результат принят
    ВАрхиве --> [*]
```

### 5. Диаграмма последовательности регистрации

![Последовательность](docs/diagrams/sequence.png)

```mermaid
sequenceDiagram
    actor Секретарь
    participant UI as React UI
    participant API as Django REST API
    participant DB as PostgreSQL
    Секретарь->>UI: Заполняет карточку
    UI->>API: POST /api/documents/
    API->>API: Проверка полей
    API->>DB: INSERT Document
    DB-->>API: ID и регистрационный номер
    API-->>UI: 201 Created + JSON
    UI-->>Секретарь: Подтверждение
```

### 6. Диаграмма активности выполнения поручения

![Активность](docs/diagrams/activity.png)

```mermaid
flowchart TD
    A([Начало]) --> B[Исполнитель открывает поручение]
    B --> C[Изучает карточку и материалы]
    C --> D[Выполняет поручение]
    D --> E[Добавляет результат]
    E --> F[Отправляет на проверку]
    F --> G{Результат принят?}
    G -- Нет --> H[Контролёр указывает замечания]
    H --> D
    G -- Да --> I[Поручение закрывается]
    I --> J[Документ готовится к архивированию]
    J --> K([Завершение])
```

### 7. Диаграмма развёртывания

![Развёртывание](docs/diagrams/deployment.png)

```mermaid
flowchart TB
    subgraph Client["Клиент"]
      Browser[Браузер] --> React[React UI]
    end
    subgraph App["Приложение"]
      React -->|REST / JSON| API[Django REST API]
      API --> Logic[Бизнес-логика]
    end
    subgraph Data["Данные"]
      Logic --> DB[(PostgreSQL)]
      Logic -.-> Files[(Файловое хранилище — план)]
    end
```

## Структура репозитория

```text
DocumentFlow/
├── backend/
│   ├── config/                 # Настройки Django и URL-маршруты
│   ├── documents/
│   │   ├── models.py           # Document и Task
│   │   ├── serializers.py      # JSON-сериализация и валидация
│   │   ├── views.py            # REST ViewSet
│   │   ├── urls.py             # API-маршруты
│   │   └── tests.py            # Модульные тесты моделей
│   ├── requirements.txt
│   └── manage.py
├── frontend/
│   ├── src/
│   │   ├── App.tsx             # Реестр и форма документа
│   │   ├── main.tsx
│   │   └── style.css
│   ├── package.json
│   └── Dockerfile
├── docs/
│   ├── PROJECT_SPEC.md
│   └── diagrams/               # Mermaid и PNG-диаграммы
├── docker-compose.yml
├── .env.example
└── README.md
```

## Запуск через Docker

Требуются Docker Desktop (Windows/macOS) или Docker Engine и Docker Compose (Linux).

1. Склонируйте репозиторий:

   ```bash
   git clone https://github.com/DubstepTC/DocumentFlow.git
   cd DocumentFlow
   ```

2. Создайте локальный файл окружения:

   **Windows PowerShell**
   ```powershell
   Copy-Item .env.example .env
   ```

   **Windows CMD**
   ```cmd
   copy .env.example .env
   ```

   **macOS/Linux**
   ```bash
   cp .env.example .env
   ```

3. Запустите сервисы:

   ```bash
   docker compose up --build
   ```

4. Откройте:
   - Frontend: http://localhost:5173
   - API: http://localhost:8000/api/documents/
   - Django Admin: http://localhost:8000/admin/

5. Создайте администратора Django:

   ```bash
   docker compose exec backend python manage.py createsuperuser
   ```

Остановка:

```bash
docker compose down
```

Данные PostgreSQL сохраняются в Docker volume. Для полного удаления контейнеров вместе с данными используется `docker compose down -v` — выполняйте эту команду только если данные больше не нужны.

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

Frontend в отдельном терминале:

```bash
cd frontend
npm install
npm run dev
```

Для frontend адрес API задаётся переменной `VITE_API_URL`; значение по умолчанию — `http://localhost:8000/api`.

## Основные API-маршруты

| Метод | Маршрут | Назначение |
|---|---|---|
| GET | `/api/documents/` | Получить список документов |
| POST | `/api/documents/` | Создать документ |
| GET | `/api/documents/{id}/` | Получить карточку документа |
| GET | `/api/tasks/` | Получить список поручений |
| POST | `/api/tasks/` | Создать поручение |

Фактический перечень полей и доступные операции определяются сериализаторами и ViewSet в `backend/documents/`.

## Тестирование

Запуск тестов backend:

```bash
docker compose exec backend python manage.py test
```

Либо локально из каталога `backend`:

```bash
python manage.py test
```

В текущем архиве предусмотрены тесты генерации регистрационного номера и связи поручения с документом. Наличие тестов в репозитории не означает, что тесты автоматически запускались в каждой среде; перед сдачей проекта выполните команду и сохраните фактический результат.

## Модель данных и ограничения

В текущем коде Django реализованы две основные модели:

- `Document`: регистрационный номер, дата, тип, тема, автор и статус.
- `Task`: связь с документом, исполнитель (строковое поле), срок, статус и результат.

Расширенная ER-диаграмма включает будущие сущности пользователей, подразделений, файлов, согласований, аудита и уведомлений. Их добавление требует миграций БД, правил доступа и тестов.

## План развития

1. Реализовать аутентификацию, роли и проверку разрешений на уровне API.
2. Добавить интерфейс поручений и маршруты согласования.
3. Реализовать загрузку файлов, проверку содержимого и версионность.
4. Добавить аудит действий и уведомления.
5. Настроить безопасную конфигурацию production, HTTPS, резервное копирование и восстановление.
6. Расширить тесты: API, права доступа, валидация, интеграция и нагрузка.

## Учебное назначение и безопасность

`.env.example` содержит демонстрационные значения. Для любого реального развёртывания необходимо задать уникальный `SECRET_KEY`, надёжный пароль БД, `DEBUG=0`, ограниченный `ALLOWED_HOSTS`, HTTPS, резервное копирование, контроль доступа и безопасное хранение файлов. До реализации этих мер система предназначена только для учебной демонстрации.

## Авторство и лицензия

Учебный проект рейтинговой работы. Если проект распространяется за пределами учебной среды, добавьте файл `LICENSE` с выбранной лицензией и проверьте права на включённые материалы.
