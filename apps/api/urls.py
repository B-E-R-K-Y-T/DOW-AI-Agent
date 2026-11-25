from django.urls import include, path
from rest_framework.routers import DefaultRouter

import apps.api.views.external.v1.users as ext_v1_users

app_name = 'api'

external_router_v1 = DefaultRouter()

external_router_v1.register(
    'users',
    ext_v1_users.UserReadOnlyModelViewSet,
    basename='users-read',
)
v1 = [
    path('v1/', include(external_router_v1.urls)),
]

urlpatterns = [
    *v1,
]
