import httpx
import asyncio

REQUEST_TIMEOUT=5.0

def fetch_sync(url: str)-> str:
    response= httpx.get(
        url,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()
    return response.text


async def fetch_async(url: str)-> str:
    async with httpx.AsyncClient(
         timeout=REQUEST_TIMEOUT
    ) as client:
       response = await client.get(url)
       response.raise_for_status()
       return response.text
