import asyncio
from .task import Task


# -----------------------------
# Async Modular Pipeline
# More Notes Here
# -----------------------------

class Pipeline:
    def __init__(self, name):
        self.name = name
        self.tasks = {}

    def add_task(self, task: Task):
        self.tasks[task.name] = task

    async def _run_task(self, task: Task, context, executed, visiting=None):
        visiting = visiting or set()
        if task.name in visiting:
            raise Exception(f"Cycle detected at task {task.name}")
        visiting.add(task.name)

        if task.name in executed:
            visiting.remove(task.name)
            return executed[task.name]

        # Run dependencies concurrently
        if task.dependencies:
            dep_results = await asyncio.gather(
                *(self._run_task(dep, context, executed, visiting) for dep in task.dependencies)
            )
            merged_dep_context = {dep.name: res for dep, res in zip(task.dependencies, dep_results)}
        else:
            merged_dep_context = {}

        # Merge with global context
        merged_context = {**context, **merged_dep_context}

        # Run the task with retries/logging/timeout handled inside task
        result = await task._execute(merged_context)
        executed[task.name] = result
        visiting.remove(task.name)
        return result

    async def run(self, context=None):
        context = context or {}
        executed = {}
        results = await asyncio.gather(
            *(self._run_task(task, context, executed) for task in self.tasks.values())
        )
        return {task.name: result for task, result in zip(self.tasks.values(), results)}