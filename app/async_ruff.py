import asyncio


async def fetchdata(param):
  print(f"We are running this {param}")
  await asyncio.sleep(param)
  print (f"Done with work {param}")
  return f"Result is {param}"


async def main():
  #if we don't make the function call as task it would work like normal sync function
  task1= asyncio.create_task(fetchdata(1)) 
  task1= asyncio.create_task(fetchdata(2)) 
  result1=await task1
  print("Task1 completed")
  result2=await task1
  print("Task2 completed")

  return [result1,result2]

results=asyncio.run(main())

print(results)