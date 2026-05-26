import logging
import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request


logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        request_id = str(uuid.uuid4())
        request.state.request_id = request_id

        start_time = time.time()

        logger.info(
            "Incoming request",
            extra={
                "request_id": request_id,
                "method": request.method,
                "path": request.url.path,
                "query_params": str(request.query_params),
                "client_host": request.client.host if request.client else None
            }
        )

        response = await call_next(request)

        process_time = time.time() - start_time

        log_data = {
            "request_id": request_id,
            "status_code": response.status_code,
            "process_time": round(process_time, 4)
        }

        if response.status_code >= 500:
            logger.error("Server error response", extra=log_data)
        elif response.status_code >= 400:
            logger.warning("Client error response", extra=log_data)
        else:
            logger.info("Successful response", extra=log_data)

        response.headers["X-Request-ID"] = request_id

        return response