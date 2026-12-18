import asyncio

from .http_client_func import fetch_async, fetch_sync

Test_URL="https://www.google.com"

async def main()-> None:
    response1= fetch_sync(Test_URL)
    print("lenth response is :",len(response1))

    response2= await fetch_async(Test_URL)
    print("lenth response is :",len(response2))

asyncio.run(main())