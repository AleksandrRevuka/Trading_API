from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Any

import click
from fastapi import FastAPI, Request
from starlette.middleware.cors import CORSMiddleware

from src.adapters.db.db_manager import AsyncDatabaseSQLAlchemyManager
from src.common.containers.container import Container
from src.config.db_config import database_config as db_config
from src.config.logging_config import LOGGER
from src.config.docs_for_swagger import openapi_tags
from src.api.all_handlers import exception_handlers
from src.api.all_routers import api_router

COLOR_URL = click.style("http://127.0.0.1:8000/docs", bold=True, fg="green", italic=True)
MESSAGE = f"Open {COLOR_URL} to start 'Platforma17' 🚀 🌘 🪐"


class CustomFastAPI(FastAPI):
    """Custom FastAPI class to include a `container` attribute."""

    def __init__(self, *args: Any, container: Container, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.container: Container = container


@asynccontextmanager
async def lifespan(app: CustomFastAPI) -> AsyncGenerator[None, None]:
    """
    Lifespan function for resource management during app lifecycle.
    """
    container = app.container

    # Initialization of the database in the app
    db: AsyncDatabaseSQLAlchemyManager = container.db_manager()
    await db.connect(echo=db_config.DATABASE_ECHO)
    await db.create_database()
    db.init_session_factory()

    # Initialization of the httpx client in the app
    # http_client = container.http_client()
    # http_client.init_client()

    yield

    await db.disconnect()
    # await http_client.close_client()

    LOGGER.info(f"Container app stopped. Id {id(container)}", "stopped")
    LOGGER.info(f"FastAPI app stopped. Id {id(app)}", "stopped")


def create_app() -> CustomFastAPI:
    """
    Create and return a FastAPI app instance.
    """
    LOGGER.info(MESSAGE)

    # Initialization of the container in the app
    container = Container()
    container.check_dependencies()
    container.init_resources()
    LOGGER.info(f"Container started. Id {id(container)}", "started")

    app = CustomFastAPI(
        title="Platforma17 app",
        swagger_ui_parameters={"operationsSorter": "method"},
        openapi_tags=openapi_tags,
        container=container,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://127.0.0.1:8000",
        ],
        allow_credentials=True,
        allow_methods=["GET", "POST", "OPTIONS", "DELETE", "PATCH", "PUT"],
        allow_headers=["Content-Type", "Authorization"],
        expose_headers=["Set-Cookie"],
    )

    for handler in exception_handlers:
        handler(app)

    app.include_router(api_router)

    LOGGER.info(f"FastAPI started. Id {id(app)}", "started")

    return app


app = create_app()
