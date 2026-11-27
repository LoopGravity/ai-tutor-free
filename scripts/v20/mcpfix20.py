"""v20: rewrite the old g-mcp lesson (written for 2025-06-18 / 2025-11-25) so it teaches the MCP 2026-07-28 stateless revision, consistent with g-wire (v19).
Facts used (all from the 2026-07-28 spec pages fetched 26 Nov 2026, saved copies in /workspace/aafs/spec): no initialize/notifications/initialized and no sessions;
protocolVersion and clientCapabilities in _meta on every request; server/discover; resultType on every result; -32602, -32022, -32021; newline-delimited stdio; Mcp-Session-Id and SSE resumability removed;
Roots, Sampling and Logging deprecated. The old handshake is kept, but labelled as the earlier revisions (2025-11-25 and earlier)."""
import json, re
from helpers10 import Q as _Q
META = ("io.modelcontextprotocol/protocolVersion", "io.modelcontextprotocol/clientCapabilities")
def _Qr(q, choices, answer, why):
    k = sum(map(ord, q)) % len(choices); ch = list(choices[-k:] + choices[:-k]) if k else list(choices)
    return _Q(q, ch, (answer + k) % len(choices), why)
EXPLAINER = ("Host/client/server, resources/tools/prompts, transports, remote stateless servers. The current revision (2026-07-28) is stateless: there is no initialize handshake, every request carries its own protocol version and client capabilities in _meta, and server/discover advertises what a server supports. "
             "Revisions up to 2025-11-25 opened with initialize. Gateways for OAuth, rate limits, audit. Manifest pinning against rug-pulls. Egress allowlists.\n\nCommon mistake: treating MCP as agent-to-agent chat. Another: broad tokens on every server.\n\nScope credentials per server and user.")
HOW3 = ("Per-request metadata (2026-07-28 revision): no initialize handshake and no session. Every request carries io.modelcontextprotocol/protocolVersion and clientCapabilities in _meta; "
        "server/discover optionally advertises versions and capabilities. Revisions up to 2025-11-25 opened with initialize, a reply and notifications/initialized; all of it is JSON-RPC 2.0.")
EXAMPLE = ("Raw JSON-RPC under the 2026-07-28 revision: the client sends {\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\",\"params\":{\"name\":\"get_order_status\",\"arguments\":{\"order_id\":\"O-123\"},"
           "\"_meta\":{\"io.modelcontextprotocol/protocolVersion\":\"2026-07-28\",\"io.modelcontextprotocol/clientCapabilities\":{}}}}. The server replies with the same id and a result with resultType \"complete\", content and isError false. "
           "A wrong version gets error -32022 with the supported versions; missing metadata gets -32602. A client may first call server/discover to learn supportedVersions and capabilities. "
           "In earlier revisions (2025-11-25 and earlier) the first message was initialize with a protocolVersion, then notifications/initialized, and only then tools/list. Every request follows the same pattern: a method name, parameters and an id that the response echoes.")
DIAGRAM = """sequenceDiagram
  participant C as MCP client
  participant S as MCP server
  C->>S: server/discover (optional, _meta has protocolVersion and clientCapabilities)
  S-->>C: supportedVersions, capabilities, ttlMs
  C->>S: tools/list (every request carries _meta)
  S-->>C: tools with JSON schemas, resultType complete
  C->>S: tools/call (id 3, name, arguments, _meta)
  S-->>C: content, isError, resultType complete
  Note over C,S: Earlier revisions (2025-11-25 and earlier) began with initialize and notifications/initialized"""
ALT = "Sequence diagram of the 2026-07-28 MCP revision: the client optionally calls server/discover, then lists and calls tools with metadata on every request and gets results; a note says earlier revisions began with initialize."
TAKE_EXTRA = "The 2026-07-28 revision is stateless: no initialize handshake, protocol version and capabilities travel in _meta on every request; initialize belongs to earlier revisions."
CODE_NOTE = "# The SDK handles protocol-version metadata for you (see g-wire for the raw 2026-07-28 messages).\n"
X1_EXPLAINER = ("MCP messages are JSON-RPC 2.0: a request has jsonrpc, id, method and params; a response echoes the id with result or error; a notification has no id. In the current revision (2026-07-28) there is no session: "
                "every request carries io.modelcontextprotocol/protocolVersion and clientCapabilities in _meta, every result carries resultType, and server/discover advertises supported versions, capabilities and identity. "
                "Revisions up to 2025-11-25 began with initialize and notifications/initialized. Over stdio each message is one newline-delimited line; Streamable HTTP uses POST. Writing a 100-line server by hand, as the MCP on the Wire lesson does, shows what the SDKs do for you.")
X1_SUBS = {
 "g-mcp-x1-s2": ("Per-request _meta and server/discover (earlier revisions: initialize handshake)",
                 "In 2026-07-28, protocolVersion and clientCapabilities travel in _meta on each request, and server/discover is optional but is the stdio probe that tells new servers from old ones. In earlier revisions (2025-11-25 and earlier) a session began with initialize, a reply with server capabilities, then notifications/initialized."),
 "g-mcp-x1-s3": (None, "tools/list returns tools with a JSON Schema inputSchema; tools/call takes name and arguments and returns content and isError. A tool failure is a normal result with isError true; a protocol fault is a JSON-RPC error."),
 "g-mcp-x1-s4": ("stdio framing vs Streamable HTTP", "Over stdio each JSON-RPC message is one line of JSON. Streamable HTTP uses POST. The 2026-07-28 revision removes the Mcp-Session-Id header and SSE stream resumability, so a broken response stream means the client re-issues the request with a new id."),
 "g-mcp-x1-s5": (None, "-32602 is invalid params (it now also means resource not found), -32022 unsupported protocol version and -32021 missing required client capability. A client cancels an in-progress request with a notifications/cancelled notification that names the request id."),
}
WHY = {
 "https://modelcontextprotocol.io/specification/2025-11-25": "Earlier revision (2025-11-25): base protocol, lifecycle with the initialize handshake, server features (tools, resources, prompts), client features and security principles. The current 2026-07-28 revision removed the handshake; read it as history.",
 "https://modelcontextprotocol.io/specification/2025-06-18": "Earlier revision (2025-06-18): includes the OAuth-based authorization model and structured tool output and the initialize handshake. Compare with the current 2026-07-28 revision.",
 "https://modelcontextprotocol.io/specification/latest/changelog": "The current revision removes the initialize handshake and sessions, adds server/discover and per-request _meta; this lesson now teaches that revision and labels the earlier handshake as history.",
 "https://github.com/Ramakm/agentic-ai-from-scratch": "Phase 7 builds an MCP server and client over stdio against the 2026-07-28 revision, with tests; read it beside this lesson's wire-level example.",
 "https://academy.claude.com/courses/model-context-protocol-advanced-topics": "Free official Anthropic course on production MCP features: sampling, notifications, roots, and STDIO versus StreamableHTTP. Note that the 2026-07-28 revision deprecates Roots, Sampling and Logging. Use this official URL, not the Coursera affiliate listing.",
}
NEW_RES = dict(title="MCP specification: server/discover", url="https://modelcontextprotocol.io/specification/latest/server/discover", kind="spec", level="reference",
               why="The current method that lets a client learn a server's supported versions, capabilities and identity before any other request; also the stdio probe for older servers. Read it beside this lesson's wire example.")
Q_NEW = [
 _Qr("Under the MCP 2026-07-28 revision, how does a client tell the server which protocol version and capabilities it uses?", ["In _meta on every request; there is no initialize handshake", "Once, in an initialize request that must come first", "In an Mcp-Session-Id header set at connection time", "By opening a persistent session"], 0,
     "The 2026-07-28 revision is stateless: protocolVersion and clientCapabilities travel in _meta on each request and the server accepts or rejects each one."),
 _Qr("Which message opened an MCP session in revisions up to 2025-11-25?", ["initialize, followed by notifications/initialized", "server/discover", "tools/list", "ping"], 0,
     "Earlier revisions began with initialize and an initialized notification. The 2026-07-28 revision removed both."),
]
MARK = ("earlier revision", "2025-11-25", "2025-06-18", "revisions up to", "removed", "no initialize", "legacy", "history")
def strings(o, path=""):
    if isinstance(o, str): yield path, o
    elif isinstance(o, dict):
        for k, v in o.items(): yield from strings(v, f"{path}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strings(v, f"{path}[{i}]")
def apply(s):
    """Mutates the g-mcp subject dict s in place; returns a list of change descriptions. Idempotent (every replacement is absolute, not relative)."""
    L = s["lesson"]; log = []
    s["explainer"] = EXPLAINER; log.append("explainer")
    L["how"][3] = HOW3; log.append("how[3] session step")
    L["example"] = EXAMPLE; log.append("example"); L["diagram"] = DIAGRAM; L["diagramAlt"] = ALT; log.append("diagram")
    L["takeaways"] = [t for t in L["takeaways"] if "stateless" not in t] + [TAKE_EXTRA]; log.append("takeaways")
    if not L["code"].startswith(CODE_NOTE): L["code"] = CODE_NOTE + L["code"]
    t = next(x for x in s["topics"] if x["id"] == "g-mcp-x1"); t["explainer"] = X1_EXPLAINER; log.append("topic g-mcp-x1 explainer")
    for sub in t["subtopics"]:
        if sub["id"] in X1_SUBS:
            title, text = X1_SUBS[sub["id"]]
            if title: sub["title"] = title
            sub["text"] = text
    log.append("topic g-mcp-x1 subtopics s2-s5")
    s["quiz"] = [q for q in s["quiz"] if "must come first" not in q["q"] and "Under the MCP 2026-07-28" not in q["q"] and "opened an MCP session" not in q["q"]] + [dict(q) for q in Q_NEW]; log.append("quiz: replaced 'initialize must come first'")
    for r in s["resources"]:
        if r["url"] in WHY: r["why"] = WHY[r["url"]]
    if not any(r["url"] == NEW_RES["url"] for r in s["resources"]): s["resources"].append(dict(NEW_RES))
    log.append("resources: relabelled earlier revisions, added server/discover")
    return log
def verify(s):
    """Assertions run by the build and by QA: nothing in g-mcp teaches initialize as the current handshake."""
    errs = []; L = s["lesson"]
    for path, txt in strings({k: v for k, v in s.items() if k not in ("resources",)}):
        if re.search(r"\binitialize\b|notifications/initialized", txt):
            # quiz items and subtopics are judged as one unit with their siblings; plain fields on their own
            unit = txt
            if path.startswith("/quiz["): unit = json.dumps(s["quiz"][int(re.search(r"\[(\d+)\]", path).group(1))])
            if path.startswith("/topics[") and "subtopics" in path: unit = json.dumps(s["topics"][int(re.search(r"topics\[(\d+)\]", path).group(1))]["subtopics"][int(re.search(r"subtopics\[(\d+)\]", path).group(1))])
            if not any(m in unit.lower() for m in MARK): errs.append(f"{path}: initialize without an earlier-revision label")
    ex = L["example"]
    if "2025-06-18" in ex.split("In earlier revisions")[0]: errs.append("example still shows the 2025-06-18 handshake first")
    if not all(m in ex for m in META): errs.append("example lacks per-request _meta keys")
    if "server/discover" not in L["diagram"] or "initialize" not in L["diagram"] or "Earlier revisions" not in L["diagram"]: errs.append("diagram")
    if not any("2026-07-28" in q["q"] and q["choices"][q["answer"]].startswith("In _meta") for q in s["quiz"]): errs.append("quiz lacks the 2026-07-28 question")
    for q in s["quiz"]:
        if "must come first" in q["q"]: errs.append("old quiz item remains")
    if not any("deprecates Roots, Sampling and Logging" in r["why"] for r in s["resources"]): errs.append("deprecation note")
    for tid in ("g-mcp-x1",):
        t = next(x for x in s["topics"] if x["id"] == tid); n = len(t["explainer"].split())
        if not 60 <= n <= 150: errs.append(f"{tid} explainer words {n}")
    if len({r["url"] for r in s["resources"]}) != len(s["resources"]): errs.append("dup resources")
    return errs
