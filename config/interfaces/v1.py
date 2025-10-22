"""
🌐 Project-Level URL Configuration

This module defines all top-level API routes for the MediSense project.

Includes:
- Health check endpoint for monitoring
- Authentication endpoints (register, login, token refresh)
- Machine learning + data analysis APIs

Structure:
    /api/v1/health/                 → Service health monitor
    /api/v1/auth/                   → Authentication (JWT + Register)
"""

from django.urls import path, include
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """
    ✅ Health Check Endpoint

    A simple GET endpoint to confirm the system is running correctly.

    Returns:
        {
            "status": "healthy",
            "services": {
                "database": "connected",
                "cache": "active",
                "vault": "available"
            }
        }

    Notes:
    - Can be used by uptime monitors, container orchestration (K8s), or CI/CD tools.
    - Extend this to actually check DB, Redis, or external services if needed.
    """
    return Response(
        {
            'status': 'healthy',
            'services': {
                'database': 'connected',
                'cache': 'active',
                },
            })


urlpatterns = [
    # System health and monitoring
    path('health/', health_check, name = 'health-check'),

    # Authentication routes (JWT auth + registration)
    path('auth/', include('auth.urls')),
    ]
