"""
Development Settings Module for Django Project
Key features:

- Debug Mode: Enabled to provide detailed error pages and auto-reload.
- Allowed Hosts: Configured to accept requests from all hosts during development.
- Internal IPs: Set to localhost for debugging tools like Django Debug Toolbar.
- REST Framework Renderers: Adds BrowsableAPIRenderer to enable interactive API exploration in development.
- CORS: Allows all origins for cross-origin resource sharing, facilitating frontend development.
- Cache Backend: Uses local in-memory cache suitable for development without external dependencies.

"""

from .base import *

import os
import mongoengine

# Enable debug mode for detailed error reporting and hot reload during development
DEBUG = True

# Allow all hosts for ease of local and network testing
ALLOWED_HOSTS = ['*']

# Define internal IPs for debugging tools such as Django Debug Toolbar
INTERNAL_IPS = ['127.0.0.1']

# Extend REST framework to include Browsable API renderer for interactive API browsing
REST_FRAMEWORK['DEFAULT_RENDERER_CLASSES'] = [
    'rest_framework.renderers.JSONRenderer',
    'rest_framework.renderers.BrowsableAPIRenderer',
    ]

# Enable CORS for all origins to facilitate frontend development and testing
CORS_ALLOW_ALL_ORIGINS = True

# Use in-memory cache backend suitable for local development environment
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        },
    }
