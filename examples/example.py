import asyncio
from dagengine import Task, Pipeline


class FetchUser(Task):
    async def run(self, context):
        print("Fetching user")
        return {"user": "daniel"}


class FetchOrders(Task):
    async def run(self, context):
        print("Fetching orders")
        return {"orders": [1, 2, 3]}


class Combine(Task):
    async def run(self, context):
        user = context["FetchUser"]["user"]
        orders = context["FetchOrders"]["orders"]

        print(f"Combining data for {user}")
        return {
            "summary": f"{user} has {len(orders)} orders"
        }


class Finalize(Task):
    async def run(self, context):
        summary = context["Combine"]["summary"]
        print("Finalizing:", summary)
        return {"final": summary}


pipeline = Pipeline("demo-pipeline")


fetch_user = FetchUser("FetchUser")
fetch_orders = FetchOrders("FetchOrders")
combine = Combine("Combine").depends_on(fetch_user, fetch_orders)
finalize = Finalize("Finalize").depends_on(combine)


for task in [fetch_user, fetch_orders, combine, finalize]:
    pipeline.add_task(task)


async def main():
    result = await pipeline.run({})
    print("PIPELINE RESULT:", result)


asyncio.run(main())