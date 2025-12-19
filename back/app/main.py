from fastapi import FastAPI
from app.db.database import Base, engine
from app.routers import auth_router
from app.routers import user_router
from app.routers import meter_router
from app.routers import energy_router
from app.routers import analytics_router
from app.routers import message_router
from app.routers import blackout_router


app = FastAPI()

# Base.metadata.drop_all(bind=engine)   
Base.metadata.create_all(bind=engine)

app.include_router(auth_router.router)
app.include_router(user_router.router)
app.include_router(meter_router.router)
app.include_router(energy_router.router)
app.include_router(analytics_router.router)
app.include_router(message_router.router)
app.include_router(blackout_router.router)
