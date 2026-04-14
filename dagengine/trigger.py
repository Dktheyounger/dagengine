import asyncio

# -----------------------------
# Triggers
# More Notes Here
# -----------------------------

class Trigger:
    def __init__(self, name):
        self.name = name
        self.listeners = []

    def attach(self, pipeline):
        self.listeners.append(pipeline)

    async def fire(self, context=None):
        raise NotImplementedError


class ManualTrigger(Trigger):
    async def fire(self, context=None):
        context = context or {}
        print(f"[{self.name}] Manual trigger fired")
        await asyncio.gather(*(pipeline.run(context) for pipeline in self.listeners))
