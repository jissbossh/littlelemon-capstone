from django.test import TestCase
from rest_framework.test import APIClient
from .models import MenuItem, Booking
from django.contrib.auth.models import User

class MenuTest(TestCase):
    def test_get_item(self):
        item = MenuItem.objects.create(title="IceCream", price=80, inventory=100)
        self.assertEqual(str(item), "IceCream")

    def test_menu_api(self):
        client = APIClient()
        response = client.get('/api/menu/')
        self.assertEqual(response.status_code, 200)

class BookingTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.client = APIClient()
        self.client.login(username='testuser', password='testpassword')

    def test_create_booking(self):
        response = self.client.post('/api/bookings/', {
            'name': 'John Doe',
            'no_of_guests': 2,
            'booking_date': '2023-12-25T19:00:00Z'
        })
        self.assertEqual(response.status_code, 201)