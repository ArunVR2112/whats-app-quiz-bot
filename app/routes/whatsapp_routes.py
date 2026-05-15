from fastapi import APIRouter
from fastapi import Form

router = APIRouter(
    prefix="/whatsapp",
    tags=["WhatsApp"],
)


@router.post("/webhook")
async def whatsapp_webhook(

    Body: str = Form(...),
    From: str = Form(...),
):

    print(From)
    print(Body)

    return {
        "status": "received",
    }