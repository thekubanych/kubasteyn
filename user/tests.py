# tests.py
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import User, Product, Category, Cart, Order, Location


class UserAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser', 
            email='test@test.com', 
            password='testpass'
        )

    def test_user_registration(self):
        response = self.client.post('/api/users/', {
            'username': 'newuser',
            'email': 'new@test.com',
            'password': 'newpass123',
            'phone': '1234567890'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_user_me_endpoint(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/users/me/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'testuser')


class ProductAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(name='Test Category', slug='test-cat')
        self.product = Product.objects.create(
            name='Test Product',
            description='Test Description',
            category=self.category,
            price=99.99,
            in_stock=True
        )

    def test_product_list(self):
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_product_filter_by_category(self):
        response = self.client.get(f'/api/products/?category={self.category.id}')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_product_search(self):
        response = self.client.get('/api/products/?search=Test')
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class CartAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser', 
            email='test@test.com', 
            password='testpass'
        )
        self.category = Category.objects.create(name='Test Category', slug='test-cat')
        self.product = Product.objects.create(
            name='Test Product',
            description='Test Description',
            category=self.category,
            price=99.99,
            in_stock=True
        )
        self.client.force_authenticate(user=self.user)

    def test_get_my_cart(self):
        response = self.client.get('/api/carts/my_cart/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_add_to_cart(self):
        response = self.client.post(f'/api/products/{self.product.id}/add_to_cart/', {
            'quantity': 2
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_clear_cart(self):
        cart, _ = Cart.objects.get_or_create(user=self.user)
        response = self.client.post('/api/carts/clear/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class OrderAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@test.com',
            password='testpass'
        )
        self.category = Category.objects.create(name='Test Category', slug='test-cat')
        self.product = Product.objects.create(
            name='Test Product',
            description='Test Description',
            category=self.category,
            price=99.99,
            in_stock=True
        )
        self.order = Order.objects.create(
            user=self.user,
            total_price=99.99,
            shipping_address='123 Test St',
            payment_method='credit_card'
        )
        self.client.force_authenticate(user=self.user)

    def test_my_orders(self):
        response = self.client.get('/api/orders/my_orders/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_order_status_filter(self):
        response = self.client.get('/api/orders/?status=pending')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

User = get_user_model()

class UserTestCase(TestCase):
    def test_user_creation(self):
        user = User.objects.create_user(
            username='test',
            email='test@test.com',
            password='password123'
        )
        self.assertEqual(user.email, 'test@test.com')
        self.assertTrue(user.cart)
        self.assertTrue(user.wishlist)

class CartTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='cartuser',
            email='cart@test.com',
            password='password123'
        )
        self.category = Category.objects.create(name='Test Category')
        self.product = Product.objects.create(
            name='Test Product',
            category=self.category,
            price=100.00
        )
    
    def test_add_to_cart(self):
        cart_item = CartItem.objects.create(
            cart=self.user.cart,
            product=self.product,
            quantity=2
        )
        self.assertEqual(cart_item.quantity, 2)

class OrderTestCase(TestCase):
    def test_order_creation(self):
        user = User.objects.create_user(
            username='orderuser',
            email='order@test.com',
            password='password123'
        )
        category = Category.objects.create(name='Category')
        product = Product.objects.create(
            name='Product',
            category=category,
            price=50.00
        )
        
        order = Order.objects.create(
            user=user,
            total_price=100.00,
            shipping_address='Test Address',
            payment_method='card'
        )
        
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=2,
            price=50.00
        )
        
        self.assertEqual(order.items.count(), 1)