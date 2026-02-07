# Kubaline - E-Commerce Platform API

Полнофункциональная REST API платформа для e-commerce на Django и Django REST Framework.

## 🚀 Возможности

- ✅ Аутентификация (Session, Token, JWT)
- ✅ REST API для всех операций CRUD
- ✅ Управление товарами и категориями
- ✅ Система заказов
- ✅ Корзина и вишлист
- ✅ Система бонусов
- ✅ Уведомления
- ✅ Фильтрация и поиск
- ✅ API документация (Swagger + ReDoc)
- ✅ Полное тестирование

## 📦 Установка

```bash
# 1. Клонировать репозиторий
cd kubaline

# 2. Установить зависимости
pip install -r requirements.txt

# 3. Применить миграции
python manage.py migrate

# 4. Создать суперпользователя
python manage.py createsuperuser

# 5. Запустить сервер
python manage.py runserver
```

## 🔑 Основные Endpoints

### Аутентификация
- `POST /api/auth/token/` - Получить JWT токен
- `POST /api/auth/token/refresh/` - Обновить токен
- `GET /api/users/me/` - Мой профиль

### Товары
- `GET /api/products/` - Список товаров
- `GET /api/products/{id}/` - Детали товара
- `POST /api/products/` - Создать товар (админ)
- `POST /api/products/{id}/add_to_cart/` - Добавить в корзину
- `GET /api/products/popular/` - Популярные товары

### Категории
- `GET /api/categories/` - Список категорий
- `POST /api/categories/` - Создать категорию (админ)

### Корзина
- `GET /api/carts/my_cart/` - Моя корзина
- `POST /api/carts/clear/` - Очистить корзину
- `GET /api/cart-items/` - Товары в корзине

### Заказы
- `GET /api/orders/my_orders/` - Мои заказы
- `POST /api/orders/` - Создать заказ
- `POST /api/orders/{id}/cancel/` - Отменить заказ

### Бонусы
- `GET /api/bonus-cards/my_bonus_card/` - Моя бонусная карта
- `GET /api/bonus-transactions/` - История операций бонусов

### Вишлист
- `GET /api/wishlists/my_wishlist/` - Мой вишлист
- `POST /api/wishlists/add_product/` - Добавить в вишлист
- `POST /api/wishlists/remove_product/` - Удалить из вишлиста

### Уведомления
- `GET /api/notifications/` - Все уведомления
- `GET /api/notifications/unread/` - Непрочитанные
- `POST /api/notifications/{id}/mark_as_read/` - Отметить как прочитано

## 🔐 Аутентификация

### JWT Token (рекомендуется)

```bash
# Получить токен
curl -X POST http://localhost:8000/api/auth/token/ \
  -d "username=admin&password=admin"

# Использовать токен
curl -H "Authorization: Bearer <your_token>" \
  http://localhost:8000/api/users/me/
```

### Фильтрация и поиск

```bash
# Поиск товаров
GET /api/products/?search=iPhone

# Фильтр по категории
GET /api/products/?category=1

# Сортировка по цене
GET /api/products/?ordering=price

# Фильтр заказов по статусу
GET /api/orders/?status=pending
```

## 📚 API Документация

- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

## 🧪 Тестирование

```bash
# Запустить все тесты
python manage.py test

# Тесты конкретного модуля
python manage.py test user.tests.UserAPITestCase

# Тесты с verbose выводом
python manage.py test -v 2
```

## 📊 Модели данных

### User
- username, email, phone
- birth_date, notifications_enabled, email_confirmed

### Product
- name, description, category
- price, discount_price, in_stock, stock_quantity

### Order
- user, total_price, status (pending/processing/shipped/delivered/cancelled)
- shipping_address, payment_method

### Cart & CartItem
- Управление корзиной пользователя
- Количество товаров

### Wishlist & WishlistItem
- Сохраненные избранные товары

### BonusCard & BonusTransaction
- Система бонусов для лояльности

### Notifications
- Система уведомлений для пользователя

## ⚙️ Конфигурация

Основные настройки в `main/settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
    ],
    'PAGE_SIZE': 20,
}
```

## 👨‍💼 Админ-панель

Откройте http://localhost:8000/admin/ и введите:
- Username: `admin`
- Password: `admin`

## 📝 Лицензия

MIT License - используйте свободно!

## 🤝 Контрибьютинг

Приветствуются любые улучшения и исправления!

## 📞 Поддержка

Для вопросов создавайте issues в репозитории.

---

**Готово к сдаче!** 🎉
