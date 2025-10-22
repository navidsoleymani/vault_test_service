from django.urls import path
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db import connections
import redis
import hvac  # HashiCorp Vault client

# Redis configuration
REDIS_HOST = 'localhost'
REDIS_PORT = 6379

# Vault configuration
VAULT_URL = 'http://localhost:8200'
VAULT_TOKEN = 'your-vault-token'


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """
    ✅ Health Check Endpoint

    Performs a health check on critical system components:
    - PostgreSQL database
    - Redis cache
    - HashiCorp Vault

    Returns:
        JSON response with overall status and individual service statuses.

    Example Response:
    {
        "status": "healthy",
        "services": {
            "database": "connected",
            "cache": "active",
            "vault": "available"
        }
    }
    """

    # Check PostgreSQL connection
    try:
        db_conn = connections['default']
        db_conn.cursor()  # Attempt to get a cursor
        database_status = 'connected'
    except Exception as e:
        database_status = f'disconnected ({str(e)})'

    # Check Redis connection
    try:
        r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, socket_connect_timeout=2)
        r.ping()  # Send a ping command
        cache_status = 'active'
    except Exception as e:
        cache_status = f'inactive ({str(e)})'

    # Check Vault connection
    try:
        client = hvac.Client(url=VAULT_URL, token=VAULT_TOKEN)
        if client.is_authenticated():
            vault_status = 'available'
        else:
            vault_status = 'unauthorized'
    except Exception as e:
        vault_status = f'unavailable ({str(e)})'

    # Determine overall system health
    overall_status = 'healthy' if all(
        s in ['connected', 'active', 'available'] for s in
        [database_status, cache_status, vault_status]
    ) else 'degraded'

    # Return JSON response with service statuses
    return Response({
        'status': overall_status,
        'services': {
            'database': database_status,
            'cache': cache_status,
            'vault': vault_status,
        }
    })


# URL configuration
urlpatterns = [
    path('health/', health_check, name='health_check'),
]
