from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = '__all__'

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Цена должна быть больше 0")
        return value

    def validate(self, data):
        if not data.get('title'):
            raise serializers.ValidationError("Поле title обязательно")
        if not data.get('author'):
            raise serializers.ValidationError("Поле author обязательно")
        return data