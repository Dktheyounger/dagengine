import asyncio
from dagengine import Task, Pipeline


class A(Task):
    async def run(self, context):
        return {"value": "A"}


class B(Task):
    async def run(self, context):
        return {"value": "B"}


class Process(Task):
    async def run(self, context):
        a = context["A"]["value"]
        b = context["B"]["value"]
        return {"result": f"{a}+{b}"}


def test_pipeline_runs():
    pipeline = Pipeline("test")

    a = A("A")
    b = B("B")
    p = Process("Process").depends_on(a, b)

    for t in [a, b, p]:
        pipeline.add_task(t)

    result = asyncio.run(pipeline.run({}))

    assert "Process" in result
    assert result["Process"]["result"] == "A+B"