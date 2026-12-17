# Requires: pip install pydantic-ai-slim   (verified with pydantic-ai-slim 2.82.0; no API key, no network: TestModel/FunctionModel never call a provider)
import os
os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1"); os.environ.setdefault("PYDANTIC_AI_NO_VERSION_CHECK", "1")   # keep the run offline and quiet
from pydantic import BaseModel, Field
from pydantic_ai import Agent, RunContext, ModelRetry
from pydantic_ai.exceptions import ToolRetriesExceeded
from pydantic_ai.models import ALLOW_MODEL_REQUESTS  # noqa: F401  (set models.ALLOW_MODEL_REQUESTS = False in tests)
from pydantic_ai.models.test import TestModel
from pydantic_ai.models.function import FunctionModel, AgentInfo
from pydantic_ai.messages import ModelMessage, ModelResponse, ToolCallPart, TextPart
import pydantic_ai.models as models
models.ALLOW_MODEL_REQUESTS = False            # any accidental real-provider call now raises

class Refund(BaseModel):                       # the typed output the agent must return
    order_id: str
    eligible: bool
    reason: str = Field(min_length=3)

ORDERS = {"O-1": {"status": "delivered", "days": 12}, "O-2": {"status": "delivered", "days": 45}}
agent = Agent("test", output_type=Refund, deps_type=dict,
              instructions="Decide refund eligibility. Always look the order up first.")

@agent.tool
def lookup_order(ctx: RunContext[dict], order_id: str) -> dict:
    """Return status and days since delivery for an order."""
    if order_id not in ctx.deps:
        raise ModelRetry(f"unknown order {order_id}; ask for a valid id")   # the model sees this and retries
    return ctx.deps[order_id]

# 1) TestModel calls every tool with arguments that are schema-valid but arbitrary (here order_id "a").
#    That exercises the failure path: the tool raises ModelRetry until the retry limit is hit.
try:
    agent.run_sync("Is O-1 refundable?", deps=ORDERS, model=TestModel())
    raise AssertionError("expected the retry limit to be hit")
except ToolRetriesExceeded as e:
    print("TestModel found the retry path:", type(e).__name__)
# With call_tools=[] it skips tools and just returns schema-valid output: tests output plumbing only.
r = agent.run_sync("Is O-1 refundable?", deps=ORDERS, model=TestModel(call_tools=[]))
assert isinstance(r.output, Refund); print("TestModel(call_tools=[]) output type:", type(r.output).__name__)

# 2) FunctionModel: you script the model's turns, so you can test a specific decision path deterministically.
def scripted(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
    if len(messages) == 1:                                     # first turn: call the tool
        return ModelResponse(parts=[ToolCallPart("lookup_order", {"order_id": "O-2"})])
    out_tool = info.output_tools[0].name                       # later: return structured output via the output tool
    return ModelResponse(parts=[ToolCallPart(out_tool, {"order_id": "O-2", "eligible": False, "reason": "past 30-day window"})])

r2 = agent.run_sync("Is O-2 refundable?", deps=ORDERS, model=FunctionModel(scripted))
print("FunctionModel:", r2.output)
assert r2.output == Refund(order_id="O-2", eligible=False, reason="past 30-day window")
tool_calls = [p.tool_name for m in r2.all_messages() for p in getattr(m, "parts", []) if isinstance(p, ToolCallPart)]
assert tool_calls[0] == "lookup_order", tool_calls                # the agent looked the order up before answering
print("tool calls in order:", tool_calls)
