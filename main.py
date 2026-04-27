from fastapi import FastAPI
from general_settings import router as settings_router
from attendance_settings import router as attendance_router
from notification_settings import router as notification_router
from sms_settings import router as sms_router
from email_settings import router as email_router
from payment_settings import router as payment_router
from system_notification_settings import router as system_notification_router
from front_cms_settings import router as cms_router
from prefix_settings import router as prefix_router
from login import router as login_router
from languages import router as language_router
from role import router as role_router
from bed import router as bed_router
from bed_type import router as bedtype_router

import uvicorn

app = FastAPI()

app.include_router(settings_router)
app.include_router(attendance_router)
app.include_router(notification_router)
app.include_router(sms_router)
app.include_router(email_router)
app.include_router(payment_router)
app.include_router(system_notification_router)
app.include_router(cms_router)
app.include_router(prefix_router)
app.include_router(login_router)
app.include_router(role_router)
app.include_router(language_router)
app.include_router(bed_router)
app.include_router(bedtype_router)
if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)