from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.generics import RetrieveAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.response import Response
from rest_framework.utils.representation import serializer_repr
from rest_framework.views import APIView

from main.models import Book, Order
from main.serializers import BookSerializer


@api_view(['GET'])
# Получаем список книг из БД, сериализуем ответ и возвращаем ответ
def books_list(request):
    book = Book.objects.all()
    ser = BookSerializer(book, many=True)
    return Response(ser.data)


class CreateBookView(APIView):
    def post(self, request):
        # Получаем данные из запроса
        serializer = BookSerializer(data=request.data) #передайте данные из запроса в сериализатор
        if serializer.is_valid(raise_exception=True): #если данные валидны
            return Response('Книга успешно создана') # возвращаем ответ об этом


class BookDetailsView(RetrieveAPIView):
    #Реализована логика получения детальной информации об объекте
    #def get(self, request, book_id):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    # lookup_field = 'id'
    # lookup_url_kwarg = 'book_id'
    # реализуйте логику получения деталей одного объявления

class BookUpdateView(UpdateAPIView): #Реализована логика изменения объекта
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookDeleteView(DestroyAPIView): #Реализована логика удаления объекта
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class OrderViewSet(viewsets.ModelViewSet):
    # реализуйте CRUD для заказов
    queryset = Book.objects.all()
    serializer_class = BookSerializer
