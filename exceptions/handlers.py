import logging
import traceback

from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


logger = logging.getLogger(__name__)


class ItemNotFoundException(Exception):
    def __init__(self, item_id: int):
        self.item_id = item_id


async def item_not_found_handler(
        request: Request,
        exc: ItemNotFoundException
):
    logger.warning(
        "Item not found",
        extra={
            "item_id": exc.item_id,
            "path": request.url.path
        }
    )

    return JSONResponse(
        status_code=404,
        content={
            "detail": "Item not found",
            "item_id": exc.item_id
        }
    )


async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError
):
    body = await request.body()

    logger.error(
        "Validation error",
        extra={
            "path": request.url.path,
            "body": body.decode("utf-8"),
            "errors": exc.errors()
        }
    )

    return JSONResponse(
        status_code=422,
        content={
            "detail": "Validation error",
            "errors": exc.errors()
        }
    )


async def general_exception_handler(
        request: Request,
        exc: Exception
):
    logger.critical(
        "Unexpected server error",
        extra={
            "path": request.url.path,
            "traceback": traceback.format_exc()
        }
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal Server Error"
        }
    )