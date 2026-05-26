from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from config import setup_logging
from middleware.logging_middleware import LoggingMiddleware
from routers.todos import router
from exceptions.handlers import (
    ItemNotFoundException,
    item_not_found_handler,
    validation_exception_handler,
    general_exception_handler
)


logger = setup_logging()

app = FastAPI(
    title="Todo Service"
)

app.add_middleware(LoggingMiddleware)

app.add_exception_handler(
    ItemNotFoundException,
    item_not_found_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)

app.include_router(router)


@app.get("/")
def home():
    logger.info("Healthcheck endpoint called")

    return {
        "message": "Todo Service работает"
    }