# dagengine

A lightweight async **DAG (Directed Acyclic Graph) workflow engine** for Python.

`dagengine` lets you define tasks with dependencies and execute them concurrently using `asyncio`, with retries, timeouts, and simple orchestration.

---


# 🚀 Installation (Users)

Install the package:

```bash
pip install dagengine
```

🧪 Development Setup (using uv)

```bash
uv venv
```

Windows:
```bash
.venv\Scripts\activate
```

Mac/Linux:
```bash
source .venv/bin/activate
```

Install in editable mode:
```bash
uv pip install -e ".[dev]"
```

✅ Verify Installation

```bash
python -c "from dagengine import Task, Pipeline; print('dagengine import OK')"
```

If you see:

dagengine import OK

Your setup is correct.

🚀 Run Tests

```bash
pytest -q
```


🚀 Run Example

python examples/test_run.py


A running
B running
Process running
FINAL RESULT: {...}


🧠 What is dagengine?

A DAG (Directed Acyclic Graph) is a structure where:

Nodes = tasks
Edges = dependencies
Execution happens in correct order automatically
Independent tasks run in parallel


⚡ Features

Async-first execution (asyncio-based)
Task dependency graph
Parallel execution of independent tasks
Retry support per task
Timeout support per task
Simple trigger system
Lightweight (no external services required)


🧰 Requirements

Python 3.8+
asyncio (built-in)
uv (only for development)

Development:
- uv
- pytest (for testing)


📁 Project Structure

```bash
dagengine/
├── dagengine/
│   ├── __init__.py
│   ├── task.py
│   ├── pipeline.py
│   ├── trigger.py
│
├── examples/
│   ├── test_run.py
│   ├── examples.py
│
├── tests/
├── README.md
├── pyproject.toml
```

🧪 Example Usage

```bash
import asyncio
from dagengine import Task, Pipeline


class FetchA(Task):
    async def run(self, context):
        return {"value": "A"}


class FetchB(Task):
    async def run(self, context):
        return {"value": "B"}


class Process(Task):
    async def run(self, context):
        a = context["FetchA"]["value"]
        b = context["FetchB"]["value"]
        return {"result": f"{a}+{b}"}


pipeline = Pipeline("demo")

a = FetchA("FetchA")
b = FetchB("FetchB")
p = Process("Process").depends_on(a, b)

for task in [a, b, p]:
    pipeline.add_task(task)


async def main():
    result = await pipeline.run({})
    print(result)

asyncio.run(main())
```

⚠️ Status

This project is in early development (v0.1.0).

Expect breaking changes.


💡 Why dagengine?

Most workflow systems (Airflow, Prefect) are heavy and infrastructure-focused.

dagengine is designed to be:

lightweight
async-native
embeddable
dependency-driven instead of step-driven


🚀 Roadmap

1. Proper pytest test suite 
2. Cycle detection
3. Better Engine API (Pipeline.run() style)
4. PyPI publishing checklist
TBD
# dagengine
# dagengine
