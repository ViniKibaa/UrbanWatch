id="tw3ct3"
import httpx

async def get_weather():

    url = (
        "https://api.open-meteo.com/v1/forecast"
        "?latitude=-8.05&longitude=-34.88"
        "&current=temperature_2m,relative_humidity_2m"
    )

    async with httpx.AsyncClient() as client:

        response = await client.get(url)

        data = response.json()

        return {
            "city": "Recife",
            "temperature": data["current"]["temperature_2m"],
            "humidity": data["current"]["relative_humidity_2m"],
            "status": "online"
        }