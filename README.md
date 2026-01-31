# 🚀 CRM BizManager

Профессиональная CRM-система для автоматизации бизнес-процессов малого бизнеса. REST API на FastAPI с полным функционалом управления клиентами, заказами и задачами.

## 📋 Возможности

- ✅ **Управление клиентами** - полный CRUD, поиск, фильтрация
- ✅ **Система заказов** - создание, отслеживание статусов, привязка к клиентам
- ✅ **Менеджер задач** - назначение задач, приоритеты, дедлайны
- ✅ **JWT аутентификация** - безопасная регистрация и авторизация
- ✅ **Аналитика** - статистика по пользователям, клиентам, заказам
- ✅ **RESTful API** - автоматическая документация Swagger/OpenAPI
- ✅ **Тесты** - покрытие pytest с 7+ тестами
- ✅ **Docker** - полная контейнеризация

## 🛠 Технологии

### Backend

- **Python 3.13** - современная версия языка
- **FastAPI** - высокопроизводительный веб-фреймворк
- **SQLAlchemy** - ORM для работы с БД
- **Alembic** - система миграций БД
- **Pydantic** - валидация данных
- **JWT** - токен-based аутентификация
- **pytest** - тестирование

### База данных

- **PostgreSQL 15** - реляционная БД
- **Foreign Keys** - связи между таблицами
- **Индексы** - оптимизация запросов

### DevOps

- **Docker & Docker Compose** - контейнеризация
- **Git** - версионирование кода

## 🏗 Архитектура

```
crm-bizmanager/
├── backend/
│   ├── app/
│   │   ├── api/v1/endpoints/    # API эндпоинты
│   │   ├── core/                # Конфигурация, БД, безопасность
│   │   ├── crud/                # Операции с БД
│   │   ├── models/              # SQLAlchemy модели
│   │   └── schemas/             # Pydantic схемы
│   ├── alembic/                 # Миграции БД
│   ├── tests/                   # Тесты
│   ├── Dockerfile
│   └── docker-compose.yml
└── README.md
```

## 🚀 Быстрый старт

### Требования

- Docker и Docker Compose
- Git

### Установка и запуск

```bash
# Клонировать репозиторий
git clone https://github.com/YOUR_USERNAME/crm-bizmanager.git
cd crm-bizmanager/backend

# Запустить всё одной командой
docker-compose up --build

# API доступен по адресу:
# http://localhost:8000/docs
```

### Альтернативный запуск (без Docker)

```bash
cd backend

# Создать виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows

# Установить зависимости
pip install -r requirements.txt

# Создать .env файл
cat > .env << EOF
DATABASE_URL=postgresql://user:password@localhost:5432/crm_db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
EOF

# Запустить PostgreSQL (или использовать docker-compose для БД)
docker-compose up -d db

# Применить миграции
alembic upgrade head

# Запустить сервер
uvicorn app.main:app --reload
```

## 📚 API Эндпоинты

### Authentication

- `POST /api/v1/auth/register` - Регистрация
- `POST /api/v1/auth/login` - Вход (получение токена)

### Users

- `GET /api/v1/users/` - Список пользователей
- `GET /api/v1/users/{id}` - Получить пользователя
- `POST /api/v1/users/` - Создать пользователя

### Clients

- `GET /api/v1/clients/` - Список клиентов
- `POST /api/v1/clients/` - Создать клиента 🔒
- `GET /api/v1/clients/{id}` - Получить клиента
- `PUT /api/v1/clients/{id}` - Обновить клиента 🔒
- `DELETE /api/v1/clients/{id}` - Удалить клиента 🔒

### Orders

- `GET /api/v1/orders/` - Список заказов
- `POST /api/v1/orders/` - Создать заказ 🔒
- `GET /api/v1/orders/{id}` - Получить заказ
- `GET /api/v1/orders/client/{id}` - Заказы клиента
- `PUT /api/v1/orders/{id}` - Обновить заказ 🔒
- `DELETE /api/v1/orders/{id}` - Удалить заказ 🔒

### Tasks

- `GET /api/v1/tasks/` - Список задач (с фильтрацией)
- `POST /api/v1/tasks/` - Создать задачу 🔒
- `GET /api/v1/tasks/{id}` - Получить задачу
- `GET /api/v1/tasks/user/{id}` - Задачи пользователя
- `GET /api/v1/tasks/client/{id}` - Задачи по клиенту
- `PUT /api/v1/tasks/{id}` - Обновить задачу 🔒
- `DELETE /api/v1/tasks/{id}` - Удалить задачу 🔒

### Statistics

- `GET /api/v1/stats/` - Общая статистика системы

🔒 - требуется JWT токен

## 🧪 Тестирование

```bash
# Запустить тесты
pytest tests/ -v

# Запустить с покрытием
pytest tests/ --cov=app --cov-report=html
```

## 🗄 База данных

### Модели

#### User (Пользователи)

- Регистрация и аутентификация
- Роли (обычный/суперпользователь)
- Хеширование паролей

#### Client (Клиенты)

- Контактная информация
- Компания, адрес, заметки
- История взаимодействий

#### Order (Заказы)

- Привязка к клиенту и пользователю
- Статусы (new, in_progress, completed, cancelled)
- Сумма и описание

#### Task (Задачи)

- Назначение пользователям
- Приоритеты (low, medium, high)
- Статусы (todo, in_progress, done)
- Привязка к клиентам
- Дедлайны

### Relationships

```
User ←→ Orders (создатель)
User ←→ Tasks (создатель, исполнитель)
Client ←→ Orders (один-ко-многим)
Client ←→ Tasks (один-ко-многим)
```

## 🔐 Безопасность

- **JWT токены** - доступ к защищённым эндпоинтам
- **Хеширование паролей** - pbkdf2_sha256
- **Валидация данных** - Pydantic схемы
- **CORS** - настроенные политики доступа

## 📈 Возможные улучшения

- [ ] Frontend (React/Vue)
- [ ] WebSocket для real-time уведомлений
- [ ] Email рассылки
- [ ] Экспорт отчётов (PDF/Excel)
- [ ] Telegram бот
- [ ] CI/CD pipeline
- [ ] Мониторинг (Prometheus/Grafana)
