from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('restaurant.urls')),
    # Rutas de Djoser para usuarios y tokens
    path('api/auth/', include('djoser.urls')),
    path('api/auth/', include('djoser.urls.authtoken')),
    # Rutas para renderizar HTML estático (Home, Menu, Book)
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('menu/', TemplateView.as_view(template_name='menu.html'), name='menu-page'),
    path('book/', TemplateView.as_view(template_name='bookings.html'), name='book-page'),
]