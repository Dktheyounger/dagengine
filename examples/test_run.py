import asyncio
from dagengine import Task, Pipeline


class A(Task):
    async def run(self, context):
        print("A running")
        return {"value": "A"}


class B(Task):
    async def run(self, context):
        print("B running")
        return {"value": "B"}


class Process(Task):
    async def run(self, context):
        a = context["A"]["value"]
        b = context["B"]["value"]
        print("Process running")
        return {"result": f"{a}+{b}"}


pipeline = Pipeline("test")


a = A("A")
b = B("B")
p = Process("Process").depends_on(a, b)

for task in [a, b, p]:
    pipeline.add_task(task)


async def main():
    result = await pipeline.run({})
    print("FINAL RESULT:", result)


asyncio.run(main())