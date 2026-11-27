from django.http import Http404
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    """Uniform JSON error shape: {"success": false, "errors": ...}"""
    response = exception_handler(exc, context)
    if response is None:
        return Response(
            {"success": False, "errors": "Internal server error."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
    response.data = {"success": False, "errors": response.data}
    return response
