from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django_filters import BooleanFilter
from django_filters.rest_framework import FilterSet

User: AbstractUser = get_user_model()


class UserIsActiveFieldFilter(FilterSet):
    is_active = BooleanFilter()

    class Meta:
        model = User
        fields = ['is_active']
