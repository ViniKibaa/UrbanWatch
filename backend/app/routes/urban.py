from fastapi import APIRouter
from app.services.weather_service import get_weather
from app.services.cache_service import get_cache, set_cache
from app.services.integrity_service import generate_integrity

router = APIRouter()

@router.get("/urban-data")
async def urban_data():

    cached = get_cache("urban")

    if cached:
        return {
            "source": "cache",
            "data": cached
        }

    try:
        data = await get_weather()

        integrity = generate_integrity(data)

        data["integrity_score"] = integrity["integrity_score"]

# await db.logs.insert_one({
#     "data": data,
#     "integrity": integrity
# })

        set_cache("urban", data)

        return {
            "source": "api",
            "integrity": integrity,
            "data": data
        }

    except Exception as e:

        return {
            "source": "error",
            "message": str(e)
        }