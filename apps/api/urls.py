from django.urls import include, path
from rest_framework.routers import DefaultRouter

import apps.api.views.external.v1.accounts as external_v1_accounts
import apps.api.views.external.v1.ai_workflows as external_v1_ai_workflows

app_name = 'api'

external_router_v1 = DefaultRouter()
external_router_v1.register(
    'ai/workflows/scenario-creators',
    external_v1_ai_workflows.CreateScenarioWorkflowModelViewSet,
    basename='ai-workflows-scenario-creators',
)
external_router_v1.register(
    'ai/workflows',
    external_v1_ai_workflows.WorkflowConfigModelViewSet,
    basename='ai-workflows',
)

v1 = [
    path('v1/', include(external_router_v1.urls)),
    path('v1/me/', external_v1_accounts.UserRetrieveAPIView.as_view()),
]

urlpatterns = [
    *v1,
]
