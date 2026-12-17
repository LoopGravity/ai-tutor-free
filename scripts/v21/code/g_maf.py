# Requires: pip install agent-framework-core   (verified with agent-framework-core 1.28.0, Python 3.13).
# No model and no network: every executor here is plain Python, so the workflow graph, routing and checkpoints run offline.
# In a real system you would swap one executor for an Agent (agent_framework.Agent with a chat client) - the graph does not change.
import asyncio
from dataclasses import dataclass
from typing import Never
from agent_framework import Executor, WorkflowBuilder, WorkflowContext, handler, InMemoryCheckpointStorage

@dataclass
class Ticket:
    id: str
    text: str
    amount: float = 0.0

class Triage(Executor):                     # step 1: classify (an Agent would do this in production)
    @handler
    async def run(self, t: Ticket, ctx: WorkflowContext[Ticket]) -> None:
        await ctx.send_message(t)

class AutoRefund(Executor):                 # step 2a: deterministic action for small refunds
    @handler
    async def run(self, t: Ticket, ctx: WorkflowContext[Never, str]) -> None:
        await ctx.yield_output(f"{t.id}: refunded {t.amount:.2f} automatically")

class Escalate(Executor):                   # step 2b: anything large or unclear goes to a person
    @handler
    async def run(self, t: Ticket, ctx: WorkflowContext[Never, str]) -> None:
        await ctx.yield_output(f"{t.id}: escalated to a human (amount {t.amount:.2f})")

def build(storage=None):
    triage, refund, esc = Triage(id="triage"), AutoRefund(id="refund"), Escalate(id="escalate")
    b = WorkflowBuilder(start_executor=triage, checkpoint_storage=storage, name="refund-flow")
    b.add_edge(triage, refund, condition=lambda t: "refund" in t.text.lower() and t.amount <= 50)   # explicit, testable routing
    b.add_edge(triage, esc, condition=lambda t: not ("refund" in t.text.lower() and t.amount <= 50))
    return b.build()

async def main():
    store = InMemoryCheckpointStorage()
    wf = build(store)
    outs = []
    for t in (Ticket("T-1", "Refund please, wrong size", 19.99), Ticket("T-2", "Refund for broken TV", 899.0), Ticket("T-3", "Where is my parcel?")):
        res = await wf.run(t)
        outs += res.get_outputs()
    for o in outs: print(o)
    assert outs[0].startswith("T-1: refunded") and "escalated" in outs[1] and "escalated" in outs[2]
    cps = await store.list_checkpoints(workflow_name="refund-flow")
    print("checkpoints saved:", len(cps))
    assert len(cps) > 0                      # supersteps were checkpointed, so a crashed run could resume
asyncio.run(main())
