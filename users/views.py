from rest_framework import viewsets
from rest_framework.mixins import RetrieveModelMixin, UpdateModelMixin
from rest_framework.generics import ListAPIView
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import User, Payment
from .serializers import UserSerializer, PaymentSerializer


class UserViewSet(
    RetrieveModelMixin,
    UpdateModelMixin,
    viewsets.GenericViewSet
):
    """Получение и редактирование профиля пользователя."""

    queryset = User.objects.all()
    serializer_class = UserSerializer


class PaymentListAPIView(ListAPIView):
    """Получение списка платежей с фильтрацией и сортировкой."""

    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

    filter_backends = (DjangoFilterBackend, OrderingFilter)

    filterset_fields = (
        'paid_course',
        'paid_lesson',
        'payment_method',
    )

    ordering_fields = ('payment_date',)
    ordering = ('-payment_date',)
