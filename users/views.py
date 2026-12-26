from rest_framework import viewsets
from rest_framework.mixins import RetrieveModelMixin, UpdateModelMixin

from .models import User
from .serializers import UserSerializer


class UserViewSet(
    RetrieveModelMixin,
    UpdateModelMixin,
    viewsets.GenericViewSet
):
    """Получение и редактирование профиля пользователя."""

    queryset = User.objects.all()
    serializer_class = UserSerializer