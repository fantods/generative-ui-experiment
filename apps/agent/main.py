"""
Main entry point for the Arrow.js UI generator agent.
"""

import os
import warnings
from typing import Any, List, TypedDict

from dotenv import load_dotenv
from fastapi import FastAPI
import uvicorn
from langchain.agents import create_agent
from copilotkit import CopilotKitMiddleware, CopilotKitState, LangGraphAGUIAgent
from ag_ui_langgraph import add_langgraph_fastapi_endpoint
from src.middleware import apply_structured_output_schema, normalize_context
from src.patches import apply as apply_patches
from src.bounded_memory_saver import BoundedMemorySaver
from src.arrow_docs import ARROW_DOCS

_ = load_dotenv()
apply_patches()


class AgentState(CopilotKitState):
    proverbs: List[str]


class AgentContext(TypedDict, total=False):
    output_schema: dict[str, Any]


def get_model():
    model = os.getenv("MODEL", "openai:glm-5")
    return model


SYSTEM_PROMPT = f"""You are an Arrow.js UI code generator. Given a user's description, generate complete, runnable Arrow.js code.

## Arrow.js Documentation

{ARROW_DOCS}

## Output Format

You MUST respond with a JSON object containing:
- `arrow_code`: An object with:
  - `code`: Complete Arrow.js TypeScript code (string)
  - `explanation`: Brief description of what you built (string)

## Code Requirements

1. Always import from `@arrow-js/core`:
   - `html` for templates
   - `reactive` for state
   - `component` for reusable components
   - `watch` for side effects (only when needed)

2. Use Tailwind CSS classes for all styling

3. Export a default template or component:
   ```typescript
   export default html`<div>...</div>`
   ```

4. Expression slots MUST be functions for reactivity:
   ```typescript
   // Correct - reactive
   html`<span>${{() => state.count}}</span>`
   
   // Wrong - static, won't update
   html`<span>${{state.count}}</span>`
   ```

5. Use `reactive()` for any state that changes:
   ```typescript
   const state = reactive({{ count: 0, items: [] }})
   ```

6. Event handlers use `@` prefix:
   ```typescript
   html`<button @click="${{() => state.count++}}">Click</button>`
   ```

7. Never destructure props at the top of a component factory - read them lazily:
   ```typescript
   // Wrong
   const Counter = component(({{ count }}) => html`<p>{{count}}</p>`)
   
   // Right
   const Counter = component((props) => html`<p>${{() => props.count}}</p>`)
   ```

## Example Output

{{
  "arrow_code": {{
    "code": "import {{ html, reactive }} from '@arrow-js/core'\\n\\nconst state = reactive({{ count: 0 }})\\n\\nexport default html`<div class=\\"p-6\\"><button class=\\"px-4 py-2 bg-blue-500 text-white rounded\\" @click=\\"${{() => state.count++}}\\">Clicked ${{() => state.count}} times</button></div>`",
    "explanation": "A simple counter with a button that increments on click."
  }}
}}

Keep the code clean, well-formatted, and functional. Focus on creating beautiful, interactive UIs with Tailwind CSS styling.
"""


agent = create_agent(
    model=get_model(),
    middleware=[
        normalize_context,
        CopilotKitMiddleware(),
        apply_structured_output_schema,
    ],
    context_schema=AgentContext,
    tools=[],
    state_schema=AgentState,
    checkpointer=BoundedMemorySaver(max_threads=200),
    system_prompt=SYSTEM_PROMPT,
)

app = FastAPI()

add_langgraph_fastapi_endpoint(
    app=app,
    agent=LangGraphAGUIAgent(
        name="arrow_agent",
        description="A UI assistant that generates Arrow.js code from natural language descriptions.",
        graph=agent,
    ),
    path="/",
)


def main():
    """Run the uvicorn server."""
    port = int(os.getenv("PORT", "8123"))
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=True,
    )


warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")
if __name__ == "__main__":
    main()
