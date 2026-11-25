from rest_framework.throttling import ScopedRateThrottle
from rest_framework_api_key.permissions import HasAPIKey


class APIKeyMixin:
    authentication_classes = []
    permission_classes = [HasAPIKey]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'internal'
