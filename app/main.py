from fastapi import FastAPI
from app.core.settings import settings
from scalar_fastapi import get_scalar_api_reference
from app.router.customer import customer_router
from app.router.book import book_router

app = FastAPI(
    # meta data fastapi
    title=settings.APP_NAME,
    version=settings.VERSION,
    docs_url=None,
    redoc_url=None,
)

app.include_router(customer_router, prefix="/api")
app.include_router(router=book_router, prefix="/api")

@app.get(path="/scalar")
def get_scalar():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title
    )

