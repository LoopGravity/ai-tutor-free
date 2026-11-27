"""v19 Agentic track, Level 6 (part 1): stop reasons, tool-call hygiene, MCP on the wire."""
from common19 import R, Q, T, SUBJ, C, L, AAFS
S = []
# ------------------------------------------------------------------ g-stop
sid = "g-stop"
S.append(SUBJ(sid, "Stop Reasons, Budgets and Stuck-Loop Detection: How an Agent Run Should End",
 "Most tutorials end a run in two ways: the model answers, or the step limit trips. Real runs end in more ways, and if they all look the same in your logs you cannot tell a finished task from a stuck one. This lesson names each ending and gives it its own test.",
 "An agent loop calls a model, runs the tools it asks for, appends the results and repeats. Something has to end that loop. The normal ending is a reply with no tool calls; the OpenAI Agents SDK documents exactly this rule and raises MaxTurnsExceeded when a turn limit is passed. Everything else is a safety net: a step budget, a time budget, a cost budget, a repeated-call rule, an error-streak rule and an oscillation rule.\n\nGive every ending its own name and test, and when a safety net fires make one last model call with no tools offered, asking for the best answer from what was gathered, marked partial so callers can show a warning instead of a confident answer.",
 "Take any agent loop you have and add a stop policy with six named reasons. Write five scripted scenarios, one per safety net plus a normal finish, and assert that each ends with the right reason. Then add a wrap-up call that offers no tools and check the result is flagged partial. Finally log the stop reason on every run and chart the share per reason for a week.",
 [T(sid, "reasons", "Naming every ending",
   "A run can end normally or hit a safety net, and the two must never be confused. The normal ending is a reply with no tool calls. The OpenAI Agents SDK states that final output is text of the wanted type with no tool calls, and that exceeding max_turns raises MaxTurnsExceeded, with None disabling the limit. The Agentic AI from Scratch course adds explicit reasons for a run that never changes anything: repeated identical calls, a streak of failing steps, an exceeded time budget. Distinct names make logs searchable and dashboards honest.",
   [("Normal versus safety net", "A final answer is the goal. Every other reason means something went wrong or ran out, and should be counted separately."),
    ("Implicit versus explicit finish", "Ending on any text-only reply can end early on a thought or a tool call written as text; requiring a finish tool can run forever if the model forgets it. Measure which fails less for your model."),
    ("Log the reason", "Store the stop reason with the trace. A rising repeated_call share is an early warning that a tool description changed.")]),
  T(sid, "budgets", "Budgets, wrap-up and partial answers",
   "Budgets bound cost and time: a maximum number of steps, a wall-clock limit and a cost cap computed from tokens or tool prices. When a budget trips, the agent usually holds something useful, such as a looked-up value or a half-finished calculation. Throwing that away and returning an empty answer wastes the spend. Instead make one final call with no tools offered and an instruction to answer from the observations gathered and to say what could not be verified. Mark the result partial so interfaces can warn the reader.",
   [("Three budgets", "Steps cap loops, seconds cap latency, money caps spend. Enforce all three, because each catches failures the others miss."),
    ("Wrap-up call", "Offer no tools, forbid new actions, ask for the best answer from existing observations and for open caveats."),
    ("Partial flag", "Carry partial=true in the result so callers can show a warning, retry later or hand over to a person.")]),
  T(sid, "stuck", "Detecting a stuck loop",
   "A stuck loop repeats without progress, and three patterns cover most cases. Repeated call: the same tool with the same arguments several times in a row. Oscillation: two different calls alternating, such as computing a value and then rounding it with a function that does not exist. No progress: different calls that keep returning the same result. Each detector reads the trace, so convert every trace to one internal shape first. The course measured a small local model on a few calculator tasks and saw early quitting more often than looping, so detect both stuck and early-stop behaviour.",
   [("Repeated call", "Compare tool name and arguments over the last N steps; N of three is a common start, tune it on real traces."),
    ("Oscillation", "Look for A, B, A, B. The fix is usually to show the model both results side by side and ask it to decide."),
    ("Early quitting", "A call written as plain text, or an answer from memory after one tool call, is the opposite failure; log it too.")])],
 [Q("A run ends because the same tool call with identical arguments came back three times. What should you record?", ["A distinct stop reason such as repeated_call, plus a partial answer", "max_steps, because every limit is the same", "final_answer, since the loop ended", "Nothing, the run succeeded"], 0, "A named reason separates stuck runs from finished ones, and the wrap-up call preserves whatever was gathered as a partial answer."),
  Q("According to the OpenAI Agents SDK documentation, what happens when the loop exceeds max_turns?", ["It raises MaxTurnsExceeded", "It silently returns the last output", "It doubles the limit", "It restarts the run"], 0, "The Running agents page states that exceeding max_turns raises MaxTurnsExceeded, and that max_turns can be set to None to disable the limit."),
  Q("Why does the wrap-up call offer no tools?", ["So the model must answer from what it already gathered instead of starting new work", "To save tokens on the schema", "Because tools are slow", "To hide errors from the user"], 0, "With no tools offered the model cannot take another step, so the only thing it can do is summarise what is known and flag what is unverified."),
  Q("Calls A, B, A, B alternate with different results each time. Which detector fires?", ["Oscillation", "Repeated call", "Cost budget", "Error streak"], 0, "Oscillation looks for two distinct calls alternating, which a same-call-in-a-row rule misses.")],
 [R("OpenAI Agents SDK: Running agents (the agent loop and max_turns)", "https://openai.github.io/openai-agents-python/running_agents/", "docs", "intro", "Primary documentation of a production agent loop: the three ways a turn can end, the final-output rule, and the MaxTurnsExceeded exception for a turn limit."),
  R("Anthropic: Building effective agents", "https://www.anthropic.com/engineering/building-effective-agents", "article", "intro", "Argues for simple, composable patterns and for investing in the agent-computer interface; a good counterweight to adding loop machinery you cannot explain."),
  R("Python documentation: ast (abstract syntax trees)", "https://docs.python.org/3/library/ast.html", "docs", "intermediate", "Reference for walking syntax trees, which the code here uses to evaluate arithmetic without eval; shows the safe alternative to evaluating model-written expressions."),
  AAFS],
 L("An agent loop is a while-loop with a model call inside, so the real design question is how it stops. Most code has two endings, answer or step limit. Real systems need more: a time limit, a cost limit, a repeated-call rule, an error-streak rule and an oscillation rule, each with its own name so logs can tell a finished task from a stuck one. When a safety net fires the loop still holds useful observations, so one last model call with no tools offered turns them into a partial answer.",
   ["Define the normal ending: a reply with no tool calls, or a finish tool, and measure which your model gets wrong less often.",
    "Add safety nets: step budget, time budget, cost budget, repeated call, error streak and oscillation.",
    "Give every ending a distinct stop reason and store it with the trace.",
    "On a safety stop make one wrap-up call with no tools and mark the answer partial.",
    "Write one scripted scenario per reason and assert the reason; run them in CI."],
   "A scripted model replays five scenarios: a clean lookup, the same lookup repeated, a calculator that keeps failing, two calls that alternate, and a task that burns its cost budget. The harness reports five different stop reasons, and the budget scenario still returns an answer built from the three values it had fetched, labelled partial. Replacing the scripted model with a real one changes nothing in the harness.",
   "g_stop.py",
   ["Ending every non-answer as max_steps, which hides repeated calls, failing tools and cost overruns behind one label.", "Returning an empty result when a budget trips instead of a flagged partial answer.", "Evaluating model-written expressions with eval instead of walking the syntax tree.", "Setting the repeat threshold once and never checking it against real traces."],
   "Illustrative scenario: an internal support agent runs on a platform with a shared cost cap per ticket. The platform team stores the stop reason on every trace and reviews the share of repeated_call and error_streak weekly; a jump after a tool description change points straight at the change. Tickets that stop on budget are routed to a person with the partial answer attached.",
   ["Name every ending of an agent run and test each one.", "Only a reply with no tool calls, or a finish call, is a normal ending; everything else is a safety net.", "A no-tools wrap-up call turns a failed run into a labelled partial answer.", "Detect early quitting as well as looping; small models often do the former."],
   """flowchart TD
  S["Model call"] --> A{"Tool calls?"}
  A -- "none" --> F["final_answer"]
  A -- "yes" --> X["Run tools, append observations"]
  X --> C{"Safety nets"}
  C -- "same call x3" --> R["repeated_call"]
  C -- "failing steps" --> E["error_streak"]
  C -- "A,B,A,B" --> O["oscillation"]
  C -- "cost or steps spent" --> B["cost_budget / max_steps"]
  C -- "none fired" --> S
  R --> W["Wrap-up call, no tools: partial answer"]
  E --> W
  O --> W
  B --> W""",
   "Flowchart of an agent loop: a model call either ends with a final answer or runs tools, then four safety nets can stop the run, each leading to a no-tools wrap-up call that returns a partial answer.")))

# ------------------------------------------------------------------ g-calls
sid = "g-calls"
S.append(SUBJ(sid, "Tool-Call Hygiene: Lossless Repair, Schema Validation and Rejections the Model Can Use",
 "Models send malformed tool calls: JSON in a code fence, numbers as strings, arguments that belong to another tool. A parser that is too strict wastes steps; one that guesses invents meaning. This lesson draws the line and shows how to write a rejection the model can act on.",
 "A tool call is untrusted input produced by a probabilistic system. Treat it like any external input: parse it, repair only what cannot change its meaning, validate the rest against the tool's schema, and answer a rejection that names the argument, the allowed values and a valid example.\n\nThe rule of thumb from the Agentic AI from Scratch course is simple: if two people would agree on what the model meant, repair; otherwise ask. Stripping a code fence is repair. Guessing that look_up means lookup is not, though suggesting it in the error message is fine.",
 "Build a check_call function for two tools. Feed it twelve malformed calls: fenced JSON, trailing text, trailing comma, single quotes, a number in a string, a bad enum, an extra argument, a near-miss tool name and a payload that tries to run code. For each, decide repair or reject before running it, then compare with the output. Add one case your own agent produced.",
 [T(sid, "catalogue", "A catalogue of malformed calls",
   "Malformed calls fall into a short list. Lossless problems: a Markdown code fence around the JSON, text before or after it, a trailing comma, Python-style quotes and True or None, and a number sent as a numeric string. Meaning-changing problems: not JSON at all, the wrong shape such as an array, a missing required argument, an extra argument, a value outside an enum, a near-miss tool name and an invented tool. The first group can be repaired deterministically; the second must be rejected, because any fix is a guess about intent.",
   [("Lossless", "Fence, surrounding text, trailing comma, Python literals, exact numeric strings: two readers would agree on the meaning."),
    ("Meaning-changing", "Missing, extra or mistyped arguments and unknown tools: repairing means inventing what the model meant."),
    ("Calls written as text", "A call placed in the message body instead of the tool-call field can be rescued if it parses, so the history stays well formed.")]),
  T(sid, "validate", "Validating against the schema",
   "After repair, validate the arguments against the tool's JSON Schema: required keys, allowed keys, types and enums. A small subset covers most failures. Keep coercion narrow: the string 8611 may become the number 8611, but about 8611 must be rejected, and a boolean must not pass as a number even though Python treats it as an integer. Never run model output as code to repair it: ast.literal_eval accepts only literals, so a payload calling __import__ is rejected rather than executed. Anthropic's advice to poka-yoke tools applies here: change the arguments so mistakes are harder to make.",
   [("Subset of JSON Schema", "required, properties, additionalProperties false, type and enum catch most real mistakes."),
    ("Narrow coercion", "Coerce only values that parse exactly; reject anything that needs judgement."),
    ("Never execute", "Use json parsing and ast.literal_eval; never eval or exec model output.")]),
  T(sid, "reject", "Rejections are instructions",
   "A rejection is the only teaching signal the model gets in the middle of a run, so make it specific. Compare 'invalid arguments' with a message that names the argument, lists the allowed values and shows a valid call. Return it as a tool result, not an exception: the MCP specification says tool execution errors belong in the result with isError set to true so the model can self-correct, while protocol errors are less likely to be recovered from. Finally cap the number of corrections, because a model that keeps sending junk should stop the run, not spend its budget.",
   [("Be specific", "Name the argument, the allowed values and a valid example call; suggest a near-miss tool name but never rename automatically."),
    ("Result, not exception", "Report execution errors in the tool result so the model sees them; reserve exceptions for protocol failures."),
    ("Correction budget", "Allow a few repair or rejection rounds, then stop with a named reason from the stop policy.")])],
 [Q("A model sends the argument value \"about 8611\" for a number field. What should the checker do?", ["Reject it with a message naming the field", "Coerce it to 8611", "Round it to 8600", "Ignore the field"], 0, "Coercion is lossless only when the text parses exactly; this value needs judgement, so the only honest option is to reject and say what to send."),
  Q("Why use ast.literal_eval instead of eval to read a call written with single quotes?", ["literal_eval accepts only literals, so a payload that calls a function is rejected instead of executed", "It is faster", "eval cannot parse quotes", "literal_eval handles larger numbers"], 0, "Model output is untrusted; literal_eval can read True, None and quoted strings but cannot call anything."),
  Q("According to the MCP tools documentation, where should a tool execution error such as an out-of-range value be reported?", ["In the tool result with isError set to true", "As a transport failure", "As a server crash", "Nowhere"], 0, "The tools page says execution errors carry actionable feedback in the result so models can self-correct, while protocol errors are less likely to lead to recovery."),
  Q("The model calls look_up but the tool is named lookup. What is the right behaviour?", ["Reject and suggest 'Did you mean lookup?'", "Silently rename the call and run it", "Run both tools", "Ask the user to retype it"], 0, "A suggestion is a hint; an automatic rename is a guess that could hit a different, similarly named tool with side effects.")],
 [R("MCP specification: Tools (execution errors versus protocol errors)", "https://modelcontextprotocol.io/specification/latest/server/tools", "spec", "intermediate", "Defines tools/list and tools/call and distinguishes protocol errors from tool execution errors reported with isError, which is the right place for self-correcting feedback."),
  R("Anthropic: Building effective agents (the agent-computer interface)", "https://www.anthropic.com/engineering/building-effective-agents", "article", "intro", "Advice to poka-yoke tools, test how the model uses them, and write tool descriptions like a docstring for a junior developer; the design side of this lesson's checker."),
  R("OpenAI Agents SDK: Running agents (ModelBehaviorError)", "https://openai.github.io/openai-agents-python/running_agents/", "docs", "intermediate", "Lists the SDK's exceptions, including ModelBehaviorError for malformed JSON in tool calls, showing what a production runner does when a call cannot be used."),
  R("Python documentation: ast (literal_eval)", "https://docs.python.org/3/library/ast.html", "docs", "intermediate", "Reference for ast.literal_eval, which evaluates only Python literals; the safe way to accept single-quoted or Python-style arguments without executing anything."),
  AAFS],
 L("Models are good at deciding which tool to call and unreliable at formatting the call exactly. So the checker between the model and the tool matters as much as the tool. Repair what two readers would read the same way: a code fence, a trailing comma, a numeric string. Reject everything else with a message that names the argument, the allowed values and a valid example, and return it as a tool result so the model can fix its next call.",
   ["Parse strictly first, so well-formed calls cost nothing.",
    "Apply lossless repairs in a fixed order and record which ones fired.",
    "Validate against the tool schema: required, allowed keys, types, enums; coerce only exact numeric strings.",
    "On failure return a specific tool result with isError, an allowed-values list and an example call.",
    "Cap the number of corrections and count repairs and rejections per tool to see which descriptions confuse the model."],
   "A checker handles twelve calls. Six run: one as sent and five after repair of a code fence, surrounding text, a trailing comma, single quotes and a numeric string. The other six are rejected: a non-numeric string, a bad enum, an extra argument, text that is not JSON, a near-miss tool name with a suggestion, and a payload that tries to import a module, which is rejected without executing anything.",
   "g_calls.py",
   ["Letting a lenient parser guess: renaming tools, dropping unknown arguments or rounding text to numbers.", "Returning a bare 'invalid arguments' that tells the model nothing.", "Repairing with eval or exec, which turns a formatting error into code execution.", "Not counting repairs, so you never learn which tool schema confuses the model."],
   "Illustrative scenario: a platform team logs, per tool, how many calls were valid as sent, repaired, or rejected, and why. One tool shows many 'unexpected argument' rejections because two tools share a parameter name; renaming the parameter and shortening the tool list for that step cuts rejections without touching the model.",
   ["Repair only what two readers would read the same way; reject the rest.", "A rejection is the model's only mid-run teaching signal: name the argument, the allowed values and an example.", "Never run model output as code to repair it; use json and ast.literal_eval.", "Count valid, repaired and rejected calls per tool; the counts tell you where to fix descriptions."],
   """flowchart LR
  M["Model output"] --> P{"Valid JSON?"}
  P -- "yes" --> V
  P -- "no" --> Rp{"Lossless repair possible?"}
  Rp -- "fence, text, comma, quotes" --> V
  Rp -- "no" --> J1["Reject: not JSON, with example"]
  V{"Matches schema?"} -- "yes (exact coercion only)" --> RUN["Run tool"]
  V -- "no" --> J2["Reject: argument, allowed values, example"]
  J1 --> T["Tool result with isError, model retries"]
  J2 --> T""",
   "Flowchart of a tool-call checker: parse, attempt a lossless repair, validate against the schema, then either run the tool or return a specific rejection as a tool result.")))

# ------------------------------------------------------------------ g-wire
sid = "g-wire"
S.append(SUBJ(sid, "MCP on the Wire: Stateless JSON-RPC over stdio, server/discover and Per-Request Metadata",
 "Older MCP material, including earlier Atlas text, teaches an initialize handshake and a session. The current specification revision, 2026-07-28, removes both. This lesson shows the actual messages for the current revision, how a client tells old servers from new ones, and what changed.",
 "MCP messages are JSON-RPC 2.0, one per line over a child process's standard input and output. Under the 2025-11-25 revision and earlier, a connection began with an initialize request and an initialized notification, then ran as a session. The 2026-07-28 revision removes that handshake: every request carries its own protocol version and client capabilities in _meta, the server accepts or rejects each request on its own, and a new server/discover method advertises versions, capabilities and identity.\n\nA client that must talk to both eras probes with server/discover first and falls back to initialize when the answer is not a recognised modern error.",
 "Write a stateless MCP server of about sixty lines that answers server/discover, tools/list and tools/call over newline-delimited JSON, rejects a request with missing _meta using code -32602, and rejects an unsupported version with -32022 and a list of supported versions. Then write the client probe and test it against a fake legacy server that only understands initialize.",
 [T(sid, "framing", "Framing and transport: stdio",
   "On stdio the client launches the server as a subprocess and the two exchange JSON-RPC messages on its standard streams. Messages are delimited by newlines and must not contain embedded newlines. The server may write logs to standard error, but must not write anything to standard output that is not a valid MCP message, because that channel is the protocol. All server messages share the single output stream and are correlated by id. The same newline-delimited framing works over any reliable byte stream, which is why custom transports are told to reuse it.",
   [("One message per line", "json.dumps without indent produces a single line; a stray print() to stdout corrupts the stream."),
    ("stdout is the protocol", "Send logs to stderr; anything else on stdout is a protocol violation."),
    ("Correlate by id", "Responses carry the request id; notifications carry none and get no reply.")]),
  T(sid, "stateless", "The 2026-07-28 revision: no handshake, per-request _meta",
   "The 2026-07-28 changelog lists the major changes. The initialize and initialized handshake is removed. Every request carries the protocol version and client capabilities in _meta, under the keys io.modelcontextprotocol/protocolVersion and io.modelcontextprotocol/clientCapabilities, both required, with clientInfo recommended. A request missing a required field is rejected with JSON-RPC code -32602. Protocol-level sessions are gone too, so state that spans calls must travel as an explicit handle passed as an ordinary tool argument. Results now carry a resultType field, complete for ordinary results.",
   [("Per-request metadata", "Version and capabilities travel in _meta on every request, so any server process can serve any request."),
    ("Errors", "Missing required _meta gives -32602; an unsupported version gives UnsupportedProtocolVersionError, code -32022, with the supported list."),
    ("No sessions", "A connection or process is not a conversation; pass explicit, server-minted handles as tool arguments if you need state.")]),
  T(sid, "discover", "Discovery, compatibility and what is deprecated",
   "Servers must implement server/discover, which returns supportedVersions, capabilities, optional instructions, a ttlMs freshness hint and a cacheScope. Clients may call it first, and on stdio a client that must support both eras should send it first as a probe: a modern server answers, a recognised modern error identifies a modern server, and anything else identifies a legacy one, so the client falls back to initialize. The same revision deprecates Roots, Sampling and Logging, which keep working during a deprecation window, and replaces server-initiated requests with multi round-trip requests.",
   [("Probe on stdio", "Send server/discover first; modern answer or modern error means modern, anything else means fall back to initialize."),
    ("Caching hints", "ttlMs and cacheScope on discover and list results let clients cache and reduce polling."),
    ("Deprecations", "Roots, Sampling and Logging are deprecated; server-to-client input now arrives as an input_required result the client answers by retrying.")])],
 [Q("Under the 2026-07-28 MCP revision, what must every request carry?", ["The protocol version and client capabilities in _meta", "A session id header", "An initialize token", "A server certificate"], 0, "The changelog removes the handshake and sessions; version and capabilities travel in _meta on each request, and a request missing them is rejected with -32602."),
  Q("A stdio MCP server prints a debug line to standard output. What is the problem?", ["The server must not write anything to stdout that is not a valid MCP message", "Nothing, stdout is for logs", "Only a warning is raised", "It is allowed if prefixed with #"], 0, "The stdio transport page reserves stdout for protocol messages; logs belong on standard error."),
  Q("How should a client that supports both eras decide which handshake to use on stdio?", ["Send server/discover first; fall back to initialize if the reply is not a recognised modern error or result", "Always send initialize", "Ask the user", "Try random versions"], 0, "The specification describes server/discover as the stdio backward-compatibility probe, with a recognised modern error identifying a modern server."),
  Q("Your server needs to remember a shopping cart across calls under the stateless revision. What is the spec-aligned approach?", ["Mint an explicit cart handle and pass it as an ordinary tool argument", "Store the cart under the connection", "Use the Mcp-Session-Id header", "Keep the process alive and hope"], 0, "The revision removes protocol-level sessions and says cross-call state uses explicit, server-minted handles passed as tool arguments.")],
 [R("MCP specification (2026-07-28): Key changes", "https://modelcontextprotocol.io/specification/latest/changelog", "spec", "intermediate", "The authoritative list of what changed from 2025-11-25: removal of the initialize handshake and sessions, server/discover, per-request _meta, resultType, deprecations and new error codes."),
  R("MCP specification: Transports (stdio and Streamable HTTP)", "https://modelcontextprotocol.io/specification/latest/basic/transports", "spec", "intermediate", "Defines newline-delimited JSON-RPC over stdio, what may appear on stdout and stderr, and the Streamable HTTP binding; read it before writing a custom server."),
  R("MCP specification: server/discover", "https://modelcontextprotocol.io/specification/latest/server/discover", "spec", "intermediate", "Shows the discover request and response fields, caching hints and when a client should call it, including the stdio backward-compatibility probe used in this lesson."),
  R("MCP specification: Versioning and compatibility", "https://modelcontextprotocol.io/specification/latest/basic/lifecycle", "spec", "advanced", "Explains per-request version declaration, UnsupportedProtocolVersionError and the compatibility matrix between modern, legacy and dual-era clients and servers."),
  AAFS],
 L("MCP is a small protocol: JSON-RPC 2.0 messages, one per line, over a child process's standard streams. What changed in the 2026-07-28 revision is that a connection no longer has a session. There is no initialize handshake; every request says which protocol version and capabilities it uses, and the server accepts or rejects that request on its own. server/discover lets a client learn what a server supports, and doubles as the probe that tells new servers from old ones.",
   ["Frame messages as single-line JSON-RPC over stdin and stdout; log only to stderr.",
    "Require protocolVersion and clientCapabilities in _meta on every request; reject missing fields with -32602.",
    "Answer server/discover with supportedVersions, capabilities, ttlMs and cacheScope; answer a wrong version with -32022 and the supported list.",
    "Return tools/call results with resultType complete and report tool failures with isError true.",
    "In the client, probe with server/discover first and fall back to initialize when the answer is not a recognised modern error."],
   "A stateless server answers discover, list and call in-process while the transcript is printed. A call with a number where a string is expected comes back as a normal result with isError true, a request for version 1900-01-01 gets -32022 with the supported list and succeeds on retry, and a request without _meta gets -32602. A fake legacy server that only knows initialize makes the same probe report legacy.",
   "g_wire.py",
   ["Teaching or implementing the initialize handshake for a server that targets the 2026-07-28 revision.", "Printing debug output to stdout and corrupting the protocol stream.", "Treating a connection or process as a conversation instead of passing explicit handles.", "Reporting tool failures as protocol errors, which models are less likely to recover from."],
   "Illustrative scenario: a platform team runs fifty internal MCP servers, some written against the older handshake. The gateway probes each with server/discover on startup, records the era and the supported versions, and refuses to route to a server whose era it cannot speak. Upgrading a server becomes a one-line change in the registry, not a coordinated release.",
   ["The current MCP revision is stateless: version and capabilities ride in _meta on every request.", "stdout carries only protocol messages; logs go to stderr.", "server/discover advertises versions and doubles as the stdio era probe.", "Tool failures belong in results with isError, not in protocol errors."],
   """sequenceDiagram
  participant C as Client
  participant S as Server (child process)
  C->>S: server/discover with _meta version and capabilities
  alt modern server
    S-->>C: supportedVersions, capabilities, ttlMs
    C->>S: tools/list with _meta
    S-->>C: tools, resultType complete
    C->>S: tools/call with _meta
    S-->>C: content, isError
  else version unsupported
    S-->>C: error -32022 with supported list
    C->>S: retry with a listed version
  else legacy server
    S-->>C: not a recognised modern error
    C->>S: initialize (2025-11-25 era)
  end""",
   "Sequence diagram of a client probing a server with server/discover, then either listing and calling tools, retrying after an unsupported-version error, or falling back to the legacy initialize handshake.")))
