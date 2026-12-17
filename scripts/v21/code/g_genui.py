"""Generative UI: the model calls a tool; the client maps the tool result to a named UI component.
Pure Python, no React: the mapping is the same idea as AI SDK UI's Generative User Interfaces page."""
from dataclasses import dataclass

@dataclass
class ToolCall: name: str; args: dict
@dataclass
class ToolResult: name: str; data: dict

# Catalog of tools the model is allowed to call. Each tool knows how to produce data.
TOOLS = {
    "get_weather": lambda city: {"city": city, "celsius": 12, "condition": "cloudy"},
    "get_order":   lambda oid:  {"order_id": oid, "status": "shipped", "eta_days": 2},
    "search":      lambda q:    {"query": q, "hits": ["doc A", "doc B"]},
}
# Catalog of UI components. The key is the tool name: one component per tool result type.
COMPONENTS = {
    "get_weather": lambda d: f"[WeatherCard city={d['city']} {d['celsius']}C {d['condition']}]",
    "get_order":   lambda d: f"[OrderCard {d['order_id']} status={d['status']} eta={d['eta_days']}d]",
    "search":      lambda d: f"[SearchHits q={d['query']!r} n={len(d['hits'])}]",
    "text":        lambda d: f"[Text {d['text']}]",
}

def model_turn(user):                                  # a scripted "model": decide which tool (or text) to emit
    u = user.lower()
    if "weather" in u: return ToolCall("get_weather", {"city": "Berlin"})
    if "order" in u:   return ToolCall("get_order", {"oid": "O-9"})
    if "search" in u:  return ToolCall("search", {"q": "refund policy"})
    return ToolCall("text", {"text": "I can check weather, orders or search."})

def run_turn(user):
    call = model_turn(user)
    if call.name == "text": return COMPONENTS["text"](call.args)
    if call.name not in TOOLS: return COMPONENTS["text"]({"text": f"unknown tool {call.name}"})
    result = ToolResult(call.name, TOOLS[call.name](**call.args))
    return COMPONENTS[result.name](result.data)        # the generative-UI step: result -> React/component

messages = []
for u in ("What's the weather in Berlin?", "Where is order O-9?", "Search refund policy", "Hello"):
    ui = run_turn(u); messages.append((u, ui)); print(f"user: {u}\n  ui:  {ui}")
assert all(m[1].startswith("[") for m in messages)
assert "WeatherCard" in messages[0][1] and "OrderCard" in messages[1][1]
# Safety: the model can only name tools you registered; anything else falls back to text instead of rendering.
orig = model_turn
model_turn = lambda u: ToolCall("drop_tables", {})                   # a misbehaving model asks for an unregistered tool
fallback = run_turn("anything"); model_turn = orig
print("unregistered tool ->", fallback); assert fallback == "[Text unknown tool drop_tables]"
print("turns:", len(messages))
