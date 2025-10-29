

from rest_framework import serializers

from main.models import Order, Book

# Создан сериализатор для Модели Book
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['author', 'title', 'year']

# Создан сериализатор для Модели Order
class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['user_name', 'days_count', 'date', 'books']

