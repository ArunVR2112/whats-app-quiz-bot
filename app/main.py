from fastapi import FastAPI


from app.routes.whatsapp_routes import (
    router as whatsapp_router,
)

from app.routes.health_routes import (
    router as health_router,
)

from app.routes.upload_routes import (
    router as upload_router,
)

from app.core.database import Base

from app.core.database import engine

from app.core.logger import logger


# Create database tables
Base.metadata.create_all(
    bind=engine,
)

logger.info(
    "Database initialized"
)


app = FastAPI(

    title="WhatsApp Quiz Bot",

    version="1.0.0",

    description="""
    WhatsApp Quiz Bot API

    Features:
    - PDF Upload
    - Question Extraction
    - Answer Key Extraction
    - Image Extraction
    - PostgreSQL Storage
    - WhatsApp Integration
    - Gemini AI Support
    """,

    docs_url="/docs",

    redoc_url="/redoc",
)


# Register Routes
app.include_router(
    health_router,
)



app.include_router(
    whatsapp_router,
)

app.include_router(
    upload_router,
)


@app.get("/")
def root():

    return {

        "success": True,

        "application": "WhatsApp Quiz Bot",

        "version": "1.0.0",

        "status": "running",
    }



@app.on_event("startup")
async def startup_event():

    logger.info(
        "Application started successfully"
    )


@app.on_event("shutdown")
async def shutdown_event():

    logger.info(
        "Application shutdown"
    )