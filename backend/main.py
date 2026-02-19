"""Backend application entry point"""

import uvicorn

from app.main import app
from app.config import get_settings


if __name__ == "__main__":
    settings = get_settings()
    
    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        log_config=None,  # Use our custom logging
    )
