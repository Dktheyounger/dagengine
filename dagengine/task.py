import asyncio

# -----------------------------
# Base Task Class
# More Notes Here
# -----------------------------

class Task:
    def __init__(self, name, retries=0, timeout=None, logger=None):
        self.name = name
        self.dependencies = []
        self.retries = retries       # Number of retries on failure
        self.timeout = timeout       # Optional timeout in seconds
        self.logger = logger or (lambda msg: print(f"[{self.name}] {msg}"))

    def depends_on(self, *tasks):
        self.dependencies.extend(tasks)
        return self

    async def _execute(self, context):
        last_exception = None
        for attempt in range(1, self.retries + 2):
            try:
                self.logger(f"Running attempt {attempt}")
                if self.timeout:
                    return await asyncio.wait_for(self.run(context), timeout=self.timeout)
                else:
                    return await self.run(context)
            except Exception as e:
                self.logger(f"Attempt {attempt} failed: {e}")
                last_exception = e
        raise last_exception

    async def run(self, context):
        """Override in subclasses"""
        raise NotImplementedError