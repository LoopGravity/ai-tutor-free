# MCP on the wire, the 2026-07-28 revision: stateless JSON-RPC, one newline-delimited message per line.
# Client and server are in-process so the transcript is visible; on stdio the same lines travel over a child process's stdin/stdout.
import json

VERSION = "2026-07-28"; META_V = "io.modelcontextprotocol/protocolVersion"; META_C = "io.modelcontextprotocol/clientCapabilities"
TOOL = {"name": "get_weather", "description": "Current weather for a city",
        "inputSchema": {"type": "object", "properties": {"location": {"type": "string"}}, "required": ["location"], "additionalProperties": False}}

def err(i, code, msg, data=None):
    e = {"code": code, "message": msg}; e.update({"data": data} if data else {})
    return {"jsonrpc": "2.0", "id": i, "error": e}

def modern_server(line):
    """One line in, zero or one line out. No session: everything needed arrives in the request."""
    msg = json.loads(line); i, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
    if i is None: return None                                              # notifications get no response
    meta = params.get("_meta", {})
    if method == "initialize":                                             # legacy handshake is not part of this revision
        return err(i, -32601, "initialize is not supported; this server speaks " + VERSION + ". Send server/discover.", {"supported": [VERSION]})
    if META_V not in meta or META_C not in meta: return err(i, -32602, "Invalid params: _meta needs protocolVersion and clientCapabilities")
    if meta[META_V] != VERSION: return err(i, -32022, "Unsupported protocol version", {"supported": [VERSION], "requested": meta[META_V]})
    if method == "server/discover":
        res = {"supportedVersions": [VERSION], "capabilities": {"tools": {}}, "ttlMs": 3600000, "cacheScope": "public",
               "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "demo", "version": "0.1"}}}
    elif method == "tools/list": res = {"tools": [TOOL], "ttlMs": 300000, "cacheScope": "public"}
    elif method == "tools/call":
        a = params.get("arguments", {})
        if params.get("name") != "get_weather": return err(i, -32602, "Unknown tool: " + str(params.get("name")))
        ok = isinstance(a.get("location"), str) and set(a) == {"location"}
        res = {"content": [{"type": "text", "text": "72F, partly cloudy in " + a["location"] if ok else "location must be a string and the only argument"}], "isError": not ok}
    else: return err(i, -32601, "Method not found: " + str(method))
    return {"jsonrpc": "2.0", "id": i, "result": dict(res, resultType="complete")}

def legacy_server(line):                                                   # the 2025-11-25 era: session starts with initialize
    msg = json.loads(line)
    if msg.get("method") == "initialize": return {"jsonrpc": "2.0", "id": msg["id"], "result": {"protocolVersion": "2025-11-25", "capabilities": {"tools": {}}}}
    return err(msg.get("id"), -32600, "initialize first")

def send(server, method, i, params=None, version=VERSION):
    p = dict(params or {}, _meta={META_V: version, META_C: {}})
    wire = json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": p}); assert "\n" not in wire   # framing rule: no embedded newline
    out = server(wire); print(" ->", wire[:92]); print(" <-", json.dumps(out)[:130]); return out

def connect(server):
    """Probe with server/discover. A recognised modern error means modern (retry with a listed version); anything else means legacy."""
    r = send(server, "server/discover", 1)
    if "result" in r: return "modern", r["result"]["supportedVersions"]
    if r["error"]["code"] == -32022: return "modern", r["error"]["data"]["supported"]
    return "legacy", None

print("== modern server"); print(connect(modern_server))
print("== list, call, bad call"); send(modern_server, "tools/list", 2); send(modern_server, "tools/call", 3, {"name": "get_weather", "arguments": {"location": "Oslo"}})
send(modern_server, "tools/call", 4, {"name": "get_weather", "arguments": {"location": 7}})
print("== wrong version, then retry with a listed one"); send(modern_server, "tools/list", 5, version="1900-01-01")
send(modern_server, "tools/list", 6, version=VERSION)
print("== missing _meta"); print(" <-", json.dumps(modern_server(json.dumps({"jsonrpc": "2.0", "id": 7, "method": "tools/list"}))))
print("== legacy server: discover fails, so fall back to initialize"); print(connect(legacy_server))
