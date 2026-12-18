import asyncio

#after having async& await this is become a coroutine
async def get_status() -> str:
    await asyncio.sleep(10)
    return "within_sla"

async def slow_operation (delay_sec: float) -> str:
    await asyncio.sleep(delay_sec)
    return "task complete"


async def with_timeout(
        op_delay: float,
        time_out_sec:float
)-> str:
    try:
        async with asyncio.timeout(time_out_sec):
          return await slow_operation(op_delay)
    except TimeoutError:
        return "operation timeout"


async def success_worker(name:str,delay:float)-> str:
    await asyncio.sleep(delay)
    return(f"successs work by {name}")

async def fail_worker(name:str,delay:float)-> str:
    await asyncio.sleep(delay)
    ValueError(f"fail work by {name}")

# to execute courotine in excution loop we need a courotine functon a wrpper on courotine
#that would helpt to run in asyncio run.. courotine func need await for excution. without it it would be a erro specifynig await is missing with coroutine
async def main():
    status= await get_status()
    print(status)



asyncio.run(main())