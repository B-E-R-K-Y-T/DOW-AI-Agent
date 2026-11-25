from django.urls import include, path
from rest_framework.routers import DefaultRouter

import apps.api.views.external.v1.accounts as external_v1_accounts

app_name = 'api'

external_router_v1 = DefaultRouter()

v1 = [
    path('v1/', include(external_router_v1.urls)),
    path('v1/me/', external_v1_accounts.UserRetrieveAPIView.as_view()),
]

urlpatterns = [
    *v1,
]
