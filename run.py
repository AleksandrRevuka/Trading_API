import uvicorn

from src.config.app_config import uvicorn_config


def main() -> None:
    """
    Main entry point for the application.
    """
    uvicorn.run(
        "src.api.main:app",
        host=uvicorn_config.HOST,
        port=uvicorn_config.PORT,
        reload=uvicorn_config.RELOAD,
        log_level=uvicorn_config.LOG_LEVEL,
    )


if __name__ == "__main__":
    main()
