from rest_framework.views import exception_handler
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        payload = {"error": "Request failed", "details": response.data}
        if isinstance(response.data, dict) and "detail" in response.data:
            payload["error"] = response.data["detail"]
            if len(response.data) == 1:
                payload["details"] = None
        response.data = payload
        return response
    return Response(
        {"error": str(exc), "details": None},
        status=500,
    )
