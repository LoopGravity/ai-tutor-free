"""v21 Agentic AI, Level 8: planning, coordination and agent frameworks."""
from common21 import R, Q, T, SUBJ, C, L, ARX
S = []
# ------------------------------------------------------------------ g-tot
sid = "g-tot"
S.append(SUBJ(sid, "Tree-of-Thoughts Search and Replanning",
 "A single chain of reasoning commits to its first idea. When early choices matter, an agent does better if it can propose several next steps, score them, keep the promising ones and back up from dead ends, and if it notices mid-task that the world is not what the plan assumed, it should replan instead of pushing on.",
 "Tree of Thoughts treats each intermediate step as a node in a search tree. A proposer generates candidate next thoughts, an evaluator scores partial states, and a search strategy (breadth-first with a beam, or depth-first with backtracking) decides what to expand. Replanning is the execution-time cousin: run the plan step by step, check each observation against the plan's assumptions, and rebuild the remaining plan from the current state when one fails.\n\nCommon mistake: adding search without improving the evaluator. Search only finds what the scorer can recognise.",
 "Drill: run the code, then change the evaluator so it also rewards states that contain 24 as a product of two remaining numbers. Report how many of the 8 puzzles each beam width now solves, and explain why exhaustive search is still the ceiling.",
 [T(sid, "search", "From one chain to a tree",
   "Chain-of-thought decoding is greedy at the level of ideas: each step is chosen once and never revisited. Tree of Thoughts generalises it by keeping several partial solutions alive. In the paper's Game of 24 experiment, GPT-4 with chain-of-thought prompting solved 4% of tasks and the tree search solved 74%. The cost is more model calls per task: every expanded node needs a proposal call and an evaluation call, so beam width and depth set your budget.",
   [("Proposer", "Generates k candidate next steps from a partial state. In code below it enumerates arithmetic moves; with a model it is a sampling prompt."),
    ("Evaluator", "Scores partial states so the search can prune. The ToT paper uses the model itself to rate states as sure, likely or impossible."),
    ("Strategy", "Breadth-first with a beam keeps the best b states per level; depth-first explores one line and backtracks when the evaluator says it is hopeless.")]),
  T(sid, "eval", "The evaluator is the bottleneck",
   "Search multiplies the evaluator's judgement. In the code, a weak heuristic (distance of the closest number to 24) guides a beam. Greedy solved 2 of 8 solvable puzzles; beam 5 solved 3, beam 50 solved 5, and exhaustive search solved all 8. Every miss is a search failure, not an impossible puzzle, because the exhaustive run proves each one has a solution. Widening the beam helps, but a better evaluator usually helps more per call.",
   [("Measure the ceiling", "Run an exhaustive or very wide search once on a small set so you know which failures are the search's fault."),
    ("Budget", "Cost grows with beam times depth times calls per node. Cap it, and log how often the cap was hit.")]),
  T(sid, "replan", "Replanning when the world surprises you",
   "A plan is a bet on preconditions: the stock exists, the API is up, the file is where the plan thinks it is. A robust executor checks each observation against the step's precondition. When one fails, it records why, adds the failed option to an avoid list, and asks the planner for a new plan from the current state rather than from the start. A replan limit stops the agent from oscillating forever and turns repeated failure into an escalation.",
   [("Check, then act", "Make preconditions explicit in the plan so the executor can test them. A failed check is cheaper than a failed action."),
    ("Carry the evidence", "Pass the failure reason into the replan so the planner does not choose the same option again."),
    ("Bound it", "Two or three replans, then escalate to a person with the trace.")])],
 [Q("In the Tree of Thoughts paper, what success rate did GPT-4 with chain-of-thought prompting reach on Game of 24?", ["4%", "74%", "49%", "100%"], 0, "The abstract reports 4% for chain-of-thought and 74% for Tree of Thoughts."),
  Q("The code's beam search misses puzzles that exhaustive search solves. What does that tell you?", ["The search or evaluator is the limit, not the puzzles", "The puzzles are impossible", "The proposer has a bug", "Beam search is always worse than greedy"], 0, "Exhaustive search proves every puzzle is solvable, so misses come from pruning with a weak evaluator."),
  Q("An executor finds that warehouse A is empty mid-plan. What should a replanning agent do first?", ["Record the failure and plan again from the current state, avoiding A", "Restart the whole task from the beginning", "Ignore it and ship from A", "Raise the beam width"], 0, "Replanning starts from the current state and carries the failure reason forward."),
  Q("Which knob most directly increases the number of model calls in tree search?", ["Beam width times depth", "The temperature", "The length of the system prompt", "The output format"], 0, "Each expanded node costs proposal and evaluation calls, so beam times depth sets the budget.")],
 [ARX("Tree of Thoughts: Deliberate Problem Solving with Large Language Models (Yao et al., 2023), arXiv 2305.10601", "2305.10601", "intermediate", "The source of the method: proposer, state evaluator and BFS or DFS over thoughts, with the Game of 24, creative writing and mini-crossword experiments. Read section 3 next to the code in this lesson."),
  ARX("ReAct: Synergizing Reasoning and Acting in Language Models (Yao et al., 2022), arXiv 2210.03629", "2210.03629", "intro", "Interleaves reasoning with tool actions and observations, which is the loop in which replanning happens: the observation after each action is what tells the agent its plan has gone wrong."),
  ARX("Reflexion: Language Agents with Verbal Reinforcement Learning (Shinn et al., 2023), arXiv 2303.11366", "2303.11366", "intermediate", "Stores a verbal reflection after a failed attempt and feeds it into the next try, a simple way to carry failure evidence into replanning across episodes rather than within one.")],
 L("Picture solving a maze by always taking the corridor that looks closest to the exit. Sometimes that works, often you hit a wall and are stuck because you never kept a backup. Tree of Thoughts keeps several corridors open, scores each, drops the hopeless ones and backs up when needed. Replanning is noticing the wall you did not expect and choosing a new route from where you stand.",
   ["Represent a partial solution as a state, and a thought as a move from one state to the next.",
    "Propose k candidate moves per state, score every resulting state with an evaluator, and keep the best b (the beam).",
    "Stop when a state passes the goal check, or when the budget is spent.",
    "During execution, test each step's precondition against the latest observation.",
    "On a failed precondition, add the failing option to an avoid list and ask the planner for a new plan from the current state, up to a replan limit."],
   "On the puzzle (3, 3, 8, 8), greedy picks the move whose result is closest to 24 and runs out of numbers. A wide search finds 8 / 3 = 8/3, then 3 - 8/3 = 1/3, then 8 / (1/3) = 24. The code prints that path. In the replanning half, the plan assumes warehouse A has stock; the check fails, the executor logs 'replan: avoid A', and the new plan ships from B.",
   "g_tot.py",
   ["Adding beam width while keeping a weak evaluator, and paying for many more calls without many more solutions.",
    "Replanning from the start of the task instead of from the current state, which repeats completed side effects.",
    "No replan limit, so the agent oscillates between two failing options.",
    "Comparing search methods on puzzles you have not checked are solvable."],
   "Illustrative scenario: a procurement agent plans to source a part from the cheapest supplier. Mid-run the supplier's API reports no stock. The executor marks that supplier unavailable, replans from the current cart, buys from the second supplier, and escalates to a buyer after two failed replans.",
   ["Tree search helps when early choices matter, and its quality is bounded by the evaluator.",
    "Measure the ceiling with exhaustive search on a small set before tuning beams.",
    "Replanning means checking preconditions, carrying the failure reason and starting from the current state, with a limit."],
   """flowchart TD
  S["Start state"] --> P["Propose k next thoughts"]
  P --> E["Evaluate each partial state"]
  E --> K["Keep best b states"]
  K --> G{"Goal reached?"}
  G -- no --> P
  G -- yes --> X["Execute plan step"]
  X --> C{"Precondition holds?"}
  C -- yes --> X
  C -- no --> R["Replan from current state, avoid failed option"]
  R --> X""",
   "Flowchart: propose thoughts, evaluate, keep the best b, loop until the goal; then execute steps, and on a failed precondition replan from the current state while avoiding the failed option.")))
# ------------------------------------------------------------------ g-blackboard
sid = "g-blackboard"
S.append(SUBJ(sid, "Blackboards, Mailboxes and Orchestrator-Worker Coordination",
 "Once you have more than one agent, the hard problem is not prompting each one but deciding how they share work and state. A shared blackboard, private mailboxes and a lead agent that spawns workers are three answers with very different costs, failure modes and privacy properties.",
 "A blackboard is a shared store that knowledge sources read from and write to; a controller picks which source runs next based on what is already posted. Mailboxes give each agent a private inbox and a router that delivers messages, so nobody sees what is not addressed to them. Orchestrator-worker, the pattern Anthropic describes for its research system, has a lead agent that decomposes the task, runs subagents in parallel with their own context, and merges their results.\n\nCommon mistake: letting every agent talk to every other agent. Messages grow with the square of the number of agents.",
 "Drill: add a third knowledge source, 'legal', that needs subquestions and posts legal_notes, and make the critic require it. Count controller steps before and after, then explain which pattern (blackboard or mailboxes) you would use if legal notes were confidential.",
 [T(sid, "bb", "The blackboard pattern",
   "The blackboard comes from classic AI systems: specialists post partial results to a common board and a controller schedules whichever specialist can make progress. For language-model agents it maps to a shared store of typed facts with write-once keys. Every agent sees the same state, which makes coordination simple and the trace easy to audit, but it also means every agent can read everything and that writes must be guarded so two agents do not overwrite each other.",
   [("Readiness", "Each knowledge source declares its inputs. The controller runs only sources whose inputs are on the board, which gives an implicit dependency graph."),
    ("Write-once keys", "Reject a second write to the same key, or version it, so concurrent agents cannot silently clobber each other."),
    ("Controller policy", "First-ready, priority or a model that chooses. Keep it deterministic in tests so traces are reproducible.")]),
  T(sid, "mail", "Mailboxes and message passing",
   "With mailboxes, agents share nothing except messages. A router delivers each message to one inbox, so a pricing agent never sees a security agent's notes unless someone forwards them. This is the shape of actor systems and of agent-to-agent protocols. It gives clear ownership and least-privilege data flow, at the price of more plumbing: you need addresses, replies, timeouts and a way to notice when a message was never answered.",
   [("Privacy by default", "An agent can only read its own box, which the code asserts."),
    ("Counting messages", "All-to-all among n agents is n times (n minus 1) messages per round: 90 for 10 agents. A hub or board keeps it linear.")]),
  T(sid, "ow", "Orchestrator-worker in production",
   "Anthropic's write-up of its multi-agent research system describes a lead agent that plans, spawns subagents to search in parallel, and synthesises their findings. A system with Claude Opus 4 as lead and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2% on their internal research evaluation, and token usage alone explained 80% of the variance in performance. The same post warns that multi-agent systems use about 15 times more tokens than chats, so they pay off only for high-value, parallelisable tasks.",
   [("When it fits", "Breadth-first research, independent subtasks, work that exceeds one context window."),
    ("When it does not", "Tasks where every agent needs the same context or where steps depend tightly on each other, such as most coding, per the same post.")])],
 [Q("Ten agents all message each other once per round. How many messages is that?", ["90", "10", "45", "100"], 0, "n times (n minus 1) = 10 times 9 = 90 directed messages."),
  Q("Which pattern lets an agent read only messages addressed to it?", ["Mailboxes with a router", "A shared blackboard", "A single shared prompt", "Broadcast chat"], 0, "Mailboxes deliver each message to one inbox; the blackboard is readable by all."),
  Q("According to Anthropic's post, roughly how many more tokens than a chat does a multi-agent system use?", ["About 15 times", "About 2 times", "About the same", "About 100 times"], 0, "The post reports about 4 times for agents and about 15 times for multi-agent systems, compared with chat."),
  Q("Why use write-once keys on a blackboard?", ["So two agents cannot silently overwrite each other's results", "To make reads faster", "To hide data from the controller", "To reduce token cost"], 0, "Concurrent writers are the main correctness risk of a shared board.")],
 [R("How we built our multi-agent research system (Anthropic)", "https://www.anthropic.com/research/multi-agent-research-system", "blog", "intermediate", "Production account of an orchestrator-worker system: lead agent and parallel subagents, the 90.2% internal-eval gain, the token-cost warning and prompting lessons for delegation. The numbers in this lesson come from this page."),
  ARX("AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation (Wu et al., 2023), arXiv 2308.08155", "2308.08155", "intermediate", "Defines conversable agents and programmable conversation patterns, a message-passing view of multi-agent systems that sits between mailboxes and group chat."),
  R("Building effective agents (Anthropic)", "https://www.anthropic.com/research/building-effective-agents", "blog", "intro", "Catalogues workflows such as orchestrator-workers, parallelisation and evaluator-optimiser, and argues for the simplest pattern that works before adding more agents.")],
 L("Think of a kitchen. In one design, every cook writes on a shared whiteboard and the head chef points at whoever can do the next step. In another, each cook gets tickets in a private tray. In a third, the head chef hands sub-orders to line cooks who work in parallel and bring dishes back. All three feed people, but they differ in who sees what, how many messages fly around, and what breaks first.",
   ["Pick the unit of sharing: a board of typed facts, private messages, or results returned to a lead agent.",
    "For a blackboard, declare each source's inputs and output key, and let a controller run any source whose inputs are present.",
    "For mailboxes, give every agent an address, deliver each message to one inbox, and track replies and timeouts.",
    "For orchestrator-worker, let the lead decompose, run workers with separate context in parallel, and merge results.",
    "Count messages and tokens per task before scaling the number of agents."],
   "In the code, the planner posts two subquestions, pricing and security post their notes, the critic checks that a SOC 2 report is mentioned, and the writer posts the answer after five controller steps. A second write to pricing_notes is rejected. The mailbox half delivers four messages in total, and the planner gets both answers while nobody can read another agent's box.",
   "g_blackboard.py",
   ["Using a shared board for data some agents must not see.",
    "Letting agents overwrite each other's keys without versioning.",
    "All-to-all chat among many agents, so cost grows with the square of the team size.",
    "Splitting tightly coupled work, such as one code change, across agents that each lack the full context."],
   "Illustrative scenario: a vendor-assessment assistant runs pricing, security and legal subagents in parallel. Security findings are confidential, so the security agent replies only to the lead's mailbox, and the final report quotes them only after a reviewer approves.",
   ["Blackboards make shared state and audit easy; mailboxes make least privilege easy; orchestrator-worker makes parallel breadth easy.",
    "Message count and token cost decide whether more agents are worth it.",
    "Guard shared writes and keep confidential data out of shared stores."],
   """flowchart TD
  L["Lead agent"] --> P["Plan subtasks"]
  P --> W1["Worker: pricing"]
  P --> W2["Worker: security"]
  W1 --> B["Blackboard: write-once keys"]
  W2 --> M["Lead mailbox: private reply"]
  B --> C["Critic checks inputs"]
  M --> C
  C --> A["Writer posts answer"]""",
   "Flowchart: a lead agent plans subtasks for pricing and security workers; pricing writes to a shared blackboard, security replies privately to the lead's mailbox; a critic checks both and a writer posts the answer."),
 case=C("Anthropic", "How we built our multi-agent research system", "https://www.anthropic.com/research/multi-agent-research-system",
   "Anthropic's research feature uses an orchestrator-worker pattern: a lead agent plans and spawns subagents that search in parallel. A system with Claude Opus 4 as lead and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2% on their internal research evaluation. The post also reports that multi-agent systems use about 15 times more tokens than chats.", sid)))
# ------------------------------------------------------------------ g-terminal
sid = "g-terminal"
S.append(SUBJ(sid, "Terminal Agents and Claude Code, Hands-On: Permissions, Hooks and Project Memory",
 "Terminal agents such as Claude Code read your repository, run shell commands and edit files. That makes them productive and makes their permission model the most important thing to understand: which commands run without asking, which are blocked, and where you can insert your own checks.",
 "Claude Code reads settings from JSON files at user, project and local scope. Permission rules are written as Tool(pattern), for example Bash(git diff *), in allow, ask and deny lists. The documentation says rules are evaluated in order deny, then ask, then allow, and the first match decides, so a broad deny beats a narrower allow. Hooks are commands that run on events such as PreToolUse and can return a permissionDecision of deny. CLAUDE.md files hold project instructions, and /init generates a starting one.\n\nCommon mistake: trying to carve an exception out of a deny rule with an allow rule. It does not work.",
 "Drill: extend SETTINGS so that 'git push origin feature/*' is asked rather than denied while pushes to main stay denied. Explain why you have to narrow the deny rule instead of adding an allow, and add an assertion for both cases.",
 [T(sid, "loop", "What a terminal agent is",
   "A terminal agent runs a loop: read the task, inspect files, propose a tool call such as a shell command or file edit, get permission, run it, read the output and continue. SWE-bench made this concrete by asking models to resolve 2,294 real GitHub issues across 12 Python repositories; in the original paper the best model, Claude 2, resolved 1.96%. The gap between that number and today's agents is mostly the loop, the tools and the permissions, not only the model.",
   [("Tools", "Shell, file read and edit, search, web fetch, and sub-agents. Each is a separate permission surface."),
    ("Observation", "Command output goes back into the context, so long logs cost tokens. Truncate and summarise."),
    ("Verification", "Tests and linters are the agent's ground truth. A terminal agent without a test command is guessing.")]),
  T(sid, "perm", "Permission rules and modes",
   "Rules live under permissions in settings files. Project settings in .claude/settings.json can be committed and shared; .claude/settings.local.json is personal and kept out of git. Rules use Tool(pattern) with wildcards, and are checked deny first, then ask, then allow. Modes change the default for unmatched actions: default prompts before most edits and commands, acceptEdits auto-accepts file edits and common filesystem commands in the working directory, plan explores without changing files, and bypassPermissions skips prompts and is meant only for isolated environments.",
   [("Precedence", "A deny rule such as Bash(aws *) blocks Bash(aws s3 ls) even if that is in allow. Narrow the deny instead."),
    ("Scope", "User settings apply everywhere, project settings to the repository, managed settings come from an administrator.")]),
  T(sid, "hooks", "Hooks and project memory",
   "Hooks run your own command on events. A PreToolUse hook receives the tool call as JSON on standard input, including tool_input.command for Bash, and can print a JSON object whose hookSpecificOutput sets permissionDecision to deny with a reason; printing nothing leaves the normal flow in charge. The documentation's example blocks rm -rf this way. CLAUDE.md files carry build commands, conventions and constraints into every session, and /init drafts one from the codebase.",
   [("Deterministic guardrails", "Hooks are code, not prompts, so they apply every time. Use them for rules the model must never break."),
    ("Keep memory short", "Put the commands and constraints the agent cannot discover itself in CLAUDE.md, not a copy of the README.")])],
 [Q("Claude Code evaluates permission rules in which order?", ["Deny, then ask, then allow", "Allow, then ask, then deny", "Most specific rule first", "Whatever order they appear in the file"], 0, "The permissions page says deny, then ask, then allow, first match wins, and specificity does not change the order."),
  Q("You deny Bash(aws *) and allow Bash(aws s3 ls). What happens to 'aws s3 ls'?", ["It is denied", "It is allowed", "It asks", "It depends on the mode"], 0, "An allow rule cannot carve an exception out of a deny rule."),
  Q("Which file is meant for personal, per-project overrides that should not be committed?", [".claude/settings.local.json", ".claude/settings.json", "CLAUDE.md", "~/.bashrc"], 0, "The settings docs describe settings.local.json as personal and kept out of git."),
  Q("A PreToolUse hook prints nothing and exits 0. What happens?", ["No decision: the normal permission flow applies", "The tool call is denied", "The session ends", "The tool call is always allowed"], 0, "The documented example exits 0 without output to make no decision.")],
 [R("Claude Code overview (Anthropic docs)", "https://code.claude.com/docs/en/overview", "docs", "intro", "Official starting point: installation commands for macOS, Linux, WSL and Windows, what the agent can do in a repository, and links to the settings, permissions and hooks pages used in this lesson."),
  R("Claude Code: configure permissions (Anthropic docs)", "https://code.claude.com/docs/en/permissions", "docs", "intermediate", "The rule syntax Tool(pattern), the deny-ask-allow evaluation order, the permission modes and examples such as why Bash(aws *) beats Bash(aws s3 ls); the evaluator in the code follows this page."),
  R("Claude Code: hooks reference (Anthropic docs)", "https://code.claude.com/docs/en/hooks", "docs", "advanced", "Every hook event, the JSON input on stdin, exit-code behaviour and the hookSpecificOutput permissionDecision format, with the block-rm example that the code's hook imitates."),
  R("Claude Code: memory and CLAUDE.md (Anthropic docs)", "https://code.claude.com/docs/en/memory", "docs", "intro", "Where CLAUDE.md files live, how they load, how /init drafts one, and how to write instructions the agent cannot discover from the code."),
  ARX("SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (Jimenez et al., 2023), arXiv 2310.06770", "2310.06770", "intermediate", "The benchmark behind most coding-agent claims: 2,294 issues from 12 Python repositories, graded by the repository's own tests. Read it to understand what a resolved-rate number does and does not measure.")],
 L("A terminal agent is a fast, tireless junior engineer with your shell open. You would not hand that person root on day one. You would say: read anything, run the tests freely, ask before committing, never push to main or delete build folders. Claude Code's permission rules and hooks are exactly that conversation written down as configuration, so it holds even when the model gets something wrong.",
   ["Install the agent and run /init in the repository to draft CLAUDE.md with build and test commands.",
    "Write permission rules in .claude/settings.json: allow read-only and test commands, ask for commits, deny pushes, deletes and network tools you do not want.",
    "Remember the order deny, ask, allow; narrow a deny rule rather than adding an allow to bypass it.",
    "Add a PreToolUse hook for rules that must hold deterministically, such as blocking compound shell commands.",
    "Review the transcript and diffs before you commit what the agent changed."],
   "The code feeds seven scripted commands through the same logic. ls -a and cat notes.txt are allowed and run in a scratch folder; 'echo hi && curl http://x' is denied by the hook because it is a compound command; git push and rm -rf are denied by rules; git commit asks. Finally it adds an allow rule for one curl URL and shows the broad deny still wins.",
   "g_terminal.py",
   ["Running in bypassPermissions mode on a machine with real credentials.",
    "Adding an allow rule and expecting it to override a deny.",
    "Putting secrets or long logs into CLAUDE.md, where they load into every session.",
    "Letting the agent push or deploy without a human looking at the diff."],
   "Illustrative scenario: a platform team commits a shared .claude/settings.json that allows tests and read-only git, asks for commits, and denies pushes and cloud CLIs. A PreToolUse hook rejects compound shell commands. Engineers keep personal tweaks in settings.local.json.",
   ["A terminal agent is a loop of tool calls whose safety comes from permissions, not from the prompt.",
    "Deny beats ask beats allow, and first match wins.",
    "Hooks give deterministic guardrails; CLAUDE.md gives durable project context."],
   """flowchart TD
  M["Model proposes Bash command"] --> H["PreToolUse hook reads JSON"]
  H -- "deny" --> X["Blocked with reason"]
  H -- "no decision" --> D{"Deny rule matches?"}
  D -- yes --> X
  D -- no --> A{"Ask rule matches?"}
  A -- yes --> U["Prompt the user"]
  A -- no --> W{"Allow rule matches?"}
  W -- yes --> R["Run command"]
  W -- no --> U""",
   "Flowchart: a proposed Bash command goes to a PreToolUse hook, which may deny it; otherwise deny rules are checked, then ask rules, then allow rules; unmatched commands prompt the user.")))
# ------------------------------------------------------------------ g-genui
sid = "g-genui"
S.append(SUBJ(sid, "Generative UI: From Tool Results to Interface Components",
 "Chat is a poor interface for many tasks: an order status, a chart or a form is clearer than a paragraph. Generative UI lets the model choose which interface to show by calling a tool, while your code, not the model, decides what that tool's result looks like on screen.",
 "In the AI SDK's description, generative UI connects the results of a tool call to a React component. You give the model a prompt and a set of tools; the model may call one; the tool runs and returns data; your client renders that data with the component registered for that tool. The model never writes markup. It only picks a tool and its arguments, and the component catalog is code you review and version.\n\nCommon mistake: letting the model emit raw HTML or arbitrary component names, which turns the UI into an injection surface.",
 "Drill: add a 'compare_plans' tool whose result is a list of plans, and a PlanTable component. Then make the scripted model request 'compare_plans' with a missing argument and show the turn falls back to a text message instead of crashing.",
 [T(sid, "flow", "The generative-UI loop",
   "The loop is the tool-calling loop with one extra step at the end. The user asks something; the model sees the tools and decides to call get_weather with a city; your server runs the tool and returns structured data; the client looks up the component registered for get_weather and renders it with that data. Text replies still render as text. Because the component is chosen by the tool name, adding a new kind of UI means adding a tool and a component, both under code review.",
   [("Tool result as props", "The tool's return value becomes the component's input, so its schema is the contract between server and UI."),
    ("Streaming", "Frameworks stream tool states (called, running, done) so the component can show a loading state before the result arrives.")]),
  T(sid, "catalog", "A closed component catalog",
   "Keep a registry that maps tool names to components and refuse anything else. The code shows a misbehaving model asking for an unregistered tool, drop_tables, and the turn falls back to a plain text message. Validate tool arguments before running the tool and validate results before rendering. Escape any free text the model writes, because text that reaches a page is untrusted input exactly like text from a user.",
   [("Allow list", "One component per registered tool, versioned with the tool."),
    ("Escape text", "Never inject model-written strings as HTML. Render them as text nodes.")]),
  T(sid, "rsc", "Choosing the implementation",
   "The AI SDK documents two approaches. AI SDK UI renders tool results on the client with hooks such as useChat; AI SDK RSC streams React Server Components from the server. The RSC documentation says that package is currently experimental and recommends AI SDK UI for production, with a migration guide. The underlying idea is framework independent: a tool call produces data and a registered view renders it, which is what the Python code models.",
   [("Client rendering", "Tool results arrive as message parts; the client switches on tool name and state."),
    ("Server components", "Experimental per the docs; check the current status before you adopt it.")])],
 [Q("In generative UI as the AI SDK describes it, what connects the model's decision to the screen?", ["A tool call whose result is passed to a registered component", "The model writing HTML directly", "A screenshot of the page", "A system prompt with CSS"], 0, "Generative UI is the process of connecting tool-call results to components."),
  Q("The model asks for a component name you never registered. What should happen?", ["Fall back to text and log it", "Render it anyway", "Ask the model to write the component", "Crash the session"], 0, "A closed catalog refuses unknown tools; the code falls back to a text message."),
  Q("What does the AI SDK RSC documentation recommend for production?", ["AI SDK UI", "AI SDK RSC", "Raw HTML from the model", "No UI at all"], 0, "The RSC page says it is experimental and recommends AI SDK UI for production."),
  Q("Why escape text the model writes before showing it?", ["Model output is untrusted input and could inject markup or scripts", "It makes text shorter", "It improves model accuracy", "Browsers require it for Unicode"], 0, "Anything a model writes can carry injected content.")],
 [R("AI SDK UI: Generative User Interfaces (Vercel)", "https://ai-sdk.dev/docs/ai-sdk-ui/generative-user-interfaces", "docs", "intermediate", "Defines generative UI as connecting tool-call results to React components and walks through a weather example with useChat, tool parts and loading states; the four-step loop in this lesson is from this page."),
  R("AI SDK RSC overview (Vercel)", "https://ai-sdk.dev/docs/ai-sdk-rsc/overview", "docs", "advanced", "The server-components approach to streaming UI. Read the status note first: the page says the package is experimental and points to AI SDK UI for production and a migration guide."),
  R("Building effective agents (Anthropic): tools as the agent-computer interface", "https://www.anthropic.com/research/building-effective-agents", "blog", "intro", "Argues for investing in tool definitions as much as prompts. In generative UI the tool schema also becomes the component's props, so the same care applies twice.")],
 L("A waiter who can only talk is slower than one who can also hand you a menu, a map or a bill. Generative UI gives the assistant a drawer of ready-made cards. The model decides which card fits, and fills in the facts by calling a tool, but the cards themselves are designed and checked by your team. The model chooses; it does not draw.",
   ["Define tools with typed arguments and typed results, for example get_order returning id, status and eta.",
    "Register exactly one component per tool, keyed by tool name.",
    "On each turn, let the model answer with text or a tool call; run the tool and validate its result.",
    "Render the registered component with the result; render plain text for text replies.",
    "Refuse unknown tools and escape any model-written text."],
   "The code runs four turns. 'What's the weather in Berlin?' becomes a get_weather call rendered as a WeatherCard; 'Where is order O-9?' becomes an OrderCard with status shipped and eta 2 days; a search becomes SearchHits; 'Hello' stays text. Then a scripted model asks for drop_tables, which is not registered, and the turn falls back to a text message.",
   "g_genui.py",
   ["Letting the model generate HTML or component names freely.",
    "Rendering tool results without validating them against the component's expected shape.",
    "Building on an experimental package for production without checking its status.",
    "Putting business logic in the component instead of the tool, so the model can bypass it."],
   "Illustrative scenario: a support assistant shows an order card, a refund form and a tracking map instead of paragraphs. The refund form only appears after the refund-eligibility tool returns true, so the model cannot show a refund button for an ineligible order.",
   ["Generative UI is tool calling plus a registry from tool name to component.",
    "The model chooses tools and arguments; your code owns the components.",
    "Keep the catalog closed, validate results, escape text."],
   """flowchart TD
  U["User message"] --> M["Model with tools"]
  M -- "text" --> T["Render text"]
  M -- "tool call" --> K{"Tool registered?"}
  K -- no --> T
  K -- yes --> R["Run tool, validate result"]
  R --> C["Look up component by tool name"]
  C --> V["Render component with result"]""",
   "Flowchart: the model either replies with text, which is rendered as text, or calls a tool; unregistered tools fall back to text; registered tools run, their result is validated and rendered by the component registered for that tool.")))
# ------------------------------------------------------------------ g-pydanticai
sid = "g-pydanticai"
S.append(SUBJ(sid, "Pydantic AI, Hands-On: Typed Outputs, Tools and Offline Tests",
 "Pydantic AI is a Python agent framework built around types: the agent's output is a Pydantic model, tools are typed functions, and dependencies are injected. Its testing models let you run an agent with no API key and no network, which is how you test the code around a model before you spend tokens.",
 "An Agent takes an output_type, a deps_type and instructions. Tools are functions decorated with @agent.tool that receive a RunContext carrying the dependencies. A tool can raise ModelRetry to send an error message back to the model and let it try again, up to a retry limit. For tests, the docs recommend TestModel, which calls every tool and returns schema-valid output, and FunctionModel, where you script the model's turns yourself; setting models.ALLOW_MODEL_REQUESTS = False blocks accidental real calls.\n\nCommon mistake: treating a TestModel pass as proof the agent is good. It tests plumbing, not answers.",
 "Drill: add a second tool, refund_policy(), and change the scripted FunctionModel so it calls lookup_order, then refund_policy, then returns the output. Assert the order of tool calls and that eligible is False for O-2.",
 [T(sid, "agent", "Agents, typed output and tools",
   "You declare what the agent must return, for example a Refund model with order_id, eligible and reason, and Pydantic validates the model's answer against it. Tools are ordinary functions with type hints and a docstring, which Pydantic AI turns into a JSON schema for the model. Dependencies such as a database connection arrive through RunContext.deps, so tools are easy to swap in tests. The final structured answer is itself delivered through an output tool, which is why the code sees 'final_result' as the last tool call.",
   [("Output validation", "If the model's answer does not fit the output type, validation fails and the model can be asked to retry."),
    ("ModelRetry", "Raise it in a tool to return a correctable error to the model instead of crashing the run.")]),
  T(sid, "test", "TestModel and FunctionModel",
   "TestModel needs no script: it calls every tool with arguments that are valid for the schema but arbitrary, then returns valid output. That is useful precisely because it hits paths you forget, and the code shows it: TestModel passes order_id 'a', the tool raises ModelRetry each time, and the run stops with ToolRetriesExceeded. TestModel(call_tools=[]) skips tools and checks only the output plumbing. FunctionModel lets you script exact turns so you can assert one decision path deterministically.",
   [("Block real calls", "models.ALLOW_MODEL_REQUESTS = False in tests turns an accidental provider call into an error."),
    ("Override in place", "agent.override(model=TestModel()) replaces the model inside application code without changing it.")]),
  T(sid, "limits", "What these tests do not tell you",
   "The testing guide is explicit that unit tests check your own code around the model: tools, dependencies, output validation and failure handling, with the same result every run. They do not tell you whether the model's answers are good; that is what evaluations are for. Keep both: fast offline unit tests on every commit, and a smaller evaluation suite against the real model on a schedule or before release.",
   [("Unit tests", "Deterministic, free, run in CI. Catch broken schemas, missing deps, unhandled tool errors."),
    ("Evals", "Real model, scored outputs, tracked over time. Catch regressions in judgement.")])],
 [Q("What does TestModel do by default?", ["Calls every tool with schema-valid arguments, then returns schema-valid output", "Calls a real provider with a test key", "Returns an empty string", "Replays recorded production traffic"], 0, "The testing docs describe TestModel as calling all tools and returning text or structured output."),
  Q("A tool raises ModelRetry on every call. What eventually happens?", ["The run fails once the retry limit is exceeded", "The agent loops forever", "The tool is silently skipped", "The output type changes"], 0, "The code shows ToolRetriesExceeded after the limit."),
  Q("Which setting blocks accidental requests to real models in a test suite?", ["models.ALLOW_MODEL_REQUESTS = False", "PYDANTIC_STRICT = 1", "Agent(offline=True)", "max_tokens = 0"], 0, "The docs recommend setting ALLOW_MODEL_REQUESTS to False globally in tests."),
  Q("Your FunctionModel tests all pass. What have you shown?", ["Your code handles the scripted path correctly, not that the real model will choose it", "The model's answers are correct", "The agent is production-ready", "Latency is acceptable"], 0, "Unit tests check the code around the model; evals check answers.")],
 [R("Pydantic AI documentation: overview", "https://pydantic.dev/docs/ai/overview/", "docs", "intro", "Official docs for the framework: agents, typed outputs, tools, dependencies and model providers. Start here for installation and the agent concepts used in this lesson."),
  R("Pydantic AI: unit testing with TestModel and FunctionModel", "https://pydantic.dev/docs/ai/guides/testing/", "docs", "intermediate", "The testing guide this lesson follows: TestModel, FunctionModel, Agent.override, capture_run_messages and ALLOW_MODEL_REQUESTS, plus the reminder that unit tests do not judge answer quality."),
  R("pydantic/pydantic-ai on GitHub", "https://github.com/pydantic/pydantic-ai", "repo", "intermediate", "Source, examples and issue tracker. The lesson code was run with pydantic-ai-slim 2.82.0; check the changelog if names differ in your version.")],
 L("Typed Python made backend code safer by catching wrong shapes before runtime. Pydantic AI applies the same idea to agents: say what the answer must look like and what tools exist, and the framework checks both. Its fake models are like a flight simulator for your agent code: you can practise every path, including failures, without leaving the ground or paying for fuel.",
   ["Install pydantic-ai-slim and define a Pydantic model for the output.",
    "Create Agent('test', output_type=..., deps_type=..., instructions=...) and register tools with @agent.tool.",
    "Raise ModelRetry in tools for correctable errors such as an unknown id.",
    "In tests set models.ALLOW_MODEL_REQUESTS = False and run with TestModel or a scripted FunctionModel.",
    "Assert outputs and the order of tool calls; keep a separate evaluation suite for answer quality."],
   "The code defines a Refund output and a lookup_order tool over two orders. TestModel calls the tool with order_id 'a', which raises ModelRetry until ToolRetriesExceeded. TestModel(call_tools=[]) returns a valid Refund. A scripted FunctionModel looks up O-2 and returns eligible False with reason 'past 30-day window', and the test asserts the tool calls were lookup_order then final_result.",
   "g_pydanticai.py",
   ["Shipping after unit tests only, with no evaluation against the real model.",
    "Leaving real model requests enabled in CI, so tests cost money and flake.",
    "Swallowing tool errors instead of raising ModelRetry with a useful message.",
    "Pinning to examples from an old major version without checking the upgrade guide."],
   "Illustrative scenario: a returns team builds its refund agent with Pydantic AI. Every pull request runs FunctionModel tests for the eligible, ineligible and unknown-order paths with real requests blocked; a nightly job runs the same agent against the real model on a labelled evaluation set.",
   ["Typed outputs and typed tools catch shape errors early.",
    "TestModel finds paths you forgot; FunctionModel pins the path you care about.",
    "Unit tests check plumbing; evals check judgement. You need both."],
   """flowchart TD
  P["Prompt and deps"] --> A["Agent with output_type Refund"]
  A --> M{"Which model?"}
  M -- "TestModel" --> T1["Calls every tool with arbitrary valid args"]
  M -- "FunctionModel" --> T2["Scripted turns"]
  T1 --> L["lookup_order tool"]
  T2 --> L
  L -- "ModelRetry" --> A
  L -- "result" --> O["Validated Refund output"]""",
   "Flowchart: a prompt and dependencies go to an agent with a Refund output type; with TestModel or a scripted FunctionModel the agent calls lookup_order, which either raises ModelRetry back to the agent or returns data that ends in a validated Refund output.")))
# ------------------------------------------------------------------ g-maf
sid = "g-maf"
S.append(SUBJ(sid, "Microsoft Agent Framework, Hands-On: Agents, Graph Workflows and Checkpoints",
 "Microsoft Agent Framework is the successor to Semantic Kernel and AutoGen, built by the same teams. It separates open-ended agents from explicit workflows, and its graph workflows give you typed executors, conditional edges and checkpoints, the pieces you need to make multi-step agent systems predictable and resumable.",
 "The framework has agents (an LLM with tools, MCP servers and middleware), a harness agent for long multi-step tasks, workflows (functional or graph-based) and integrations. A graph workflow is built with WorkflowBuilder from executors connected by edges; an edge can carry a condition, and executors send messages forward or yield workflow outputs. With a checkpoint storage the workflow saves its state at each superstep so a run can be resumed. The overview's rule of thumb: if you can write a function for the task, do that instead of an agent.\n\nCommon mistake: using an agent where the steps are known. Use a workflow and put agents only in the steps that need judgement.",
 "Drill: add a third route for tickets that mention 'fraud', sending them to a FraudReview executor before escalation. Show that T-3 still escalates, that a fraud ticket passes through FraudReview, and count the checkpoints saved for each run.",
 [T(sid, "what", "What the framework is",
   "Microsoft's overview describes four areas: agents that use LLMs to process inputs and call tools and MCP servers; a harness agent with planning, context compaction, file access and tool approval for long tasks; functional and graph workflows that connect agents and functions through explicit execution paths; and integrations with model providers, tools, memory and evaluation. It is available for .NET and Python, with Go in public preview. Python installs with pip install agent-framework, and the core package is agent-framework-core.",
   [("Lineage", "The overview calls it the direct successor of Semantic Kernel and AutoGen, combining AutoGen's agent abstractions with Semantic Kernel's enterprise features."),
    ("Agents vs workflows", "Agents for open-ended or conversational tasks; workflows when steps are well defined or several agents must coordinate.")]),
  T(sid, "graph", "Executors, edges and conditions",
   "An executor is a class with a @handler method that receives a typed message and a WorkflowContext. It calls ctx.send_message to pass data along outgoing edges or ctx.yield_output to produce a workflow output. WorkflowBuilder(start_executor=...) adds edges with add_edge(source, target, condition=...), and also supports fan-out and switch-case edge groups. Because routing is in code, you can unit-test it: the code routes a small refund to AutoRefund and everything else to Escalate, without any model.",
   [("Typed messages", "WorkflowContext[OutputType] declares what an executor sends; mismatches are caught when the graph is validated."),
    ("Swap in agents", "Replace the Triage executor with an agent and the edges stay the same.")]),
  T(sid, "durable", "Checkpoints, human-in-the-loop and orchestrations",
   "Passing checkpoint_storage to the builder saves workflow state as it runs; the code uses InMemoryCheckpointStorage and finds nine checkpoints across three runs, and FileCheckpointStorage persists them to disk. The workflow capabilities page lists human-in-the-loop pauses, checkpoints and resuming, observability, visualisation, and multi-agent orchestrations: sequential, concurrent, handoff, group chat and Magentic. Checkpoints matter most when executors are agents, because each step may be a slow, paid model call that you do not want to repeat after a crash or a deployment.",
   [("Resume after a crash", "Restore from the last checkpoint instead of redoing paid model calls."),
    ("Pick an orchestration", "Sequential for pipelines, concurrent for independent work, handoff for routing, group chat for discussion.")])],
 [Q("According to Microsoft's overview, Agent Framework is the direct successor of which projects?", ["Semantic Kernel and AutoGen", "LangChain and LlamaIndex", "Bot Framework and LUIS", "Copilot Studio and Power Automate"], 0, "The overview says it is the next generation of both Semantic Kernel and AutoGen, created by the same teams."),
  Q("In a graph workflow, how does an executor produce a final result?", ["ctx.yield_output", "return value of the handler", "print()", "ctx.send_message to itself"], 0, "send_message passes data along edges; yield_output emits workflow output."),
  Q("The task has five well-defined steps and needs explicit order. What does the overview suggest?", ["A workflow", "A single autonomous agent", "Group chat among agents", "No code at all"], 0, "Use a workflow when the process has well-defined steps and you need explicit control over order."),
  Q("What do checkpoints give a long-running workflow?", ["The ability to save and restore progress", "Faster model inference", "Automatic prompt tuning", "Free tokens"], 0, "The capabilities page lists checkpoints and resuming to save and restore workflow progress.")],
 [R("Microsoft Agent Framework overview (Microsoft Learn)", "https://learn.microsoft.com/en-us/agent-framework/overview/", "docs", "intro", "The official overview: agents, harness agent, workflows and integrations, install commands for .NET, Python and Go, the agents-versus-workflows table and the lineage from Semantic Kernel and AutoGen."),
  R("Agent Framework workflow capabilities (Microsoft Learn)", "https://learn.microsoft.com/en-us/agent-framework/workflows/", "docs", "intermediate", "Lists composition, human-in-the-loop, checkpoints and resuming, observability, visualisation and the sequential, concurrent, handoff, group-chat and Magentic orchestrations."),
  R("microsoft/agent-framework on GitHub", "https://github.com/microsoft/agent-framework", "repo", "intermediate", "Source and samples for Python and .NET. The lesson code was run with agent-framework-core 1.28.0 and uses only the WorkflowBuilder, Executor, handler and checkpoint APIs from its docstrings."),
  ARX("AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation (Wu et al., 2023), arXiv 2308.08155", "2308.08155", "advanced", "The research ancestor of the framework's multi-agent side; useful for understanding conversation-based orchestration such as group chat.")],
 L("A busy support desk does not let every request wander between staff. There is a triage step, clear rules for who handles what, and a log so nothing is lost if someone goes home sick. Agent Framework's workflows are that desk in code: executors are the stations, edges with conditions are the routing rules, and checkpoints are the log that lets a run pick up where it stopped.",
   ["pip install agent-framework (or agent-framework-core for the core APIs).",
    "Write executors as classes with an @handler method taking a typed message and a WorkflowContext.",
    "Build the graph with WorkflowBuilder(start_executor=...), add_edge(source, target, condition=...), then build().",
    "Pass checkpoint_storage to save state at each superstep; use FileCheckpointStorage to survive restarts.",
    "Replace individual executors with agents only where judgement is needed, and test routing without a model."],
   "The code builds a refund flow: Triage forwards each ticket, a conditional edge sends refunds of 50 or less to AutoRefund, and everything else to Escalate. T-1 (19.99 refund) is refunded automatically, T-2 (899.00) is escalated, T-3 (a parcel question) is escalated, and the in-memory checkpoint store holds nine checkpoints for the three runs.",
   "g_maf.py",
   ["Using one autonomous agent for a process with known steps.",
    "Hiding routing logic inside prompts, where it cannot be unit-tested.",
    "Running long workflows without checkpoint storage, so a crash repeats every model call.",
    "Copying samples from preview releases without checking the current API names."],
   "Illustrative scenario: an insurer runs claims intake as a workflow. A classification agent tags each claim, conditional edges send small claims to automatic approval and the rest to an adjuster, and file checkpoints let a run resume after a deployment without re-reading documents.",
   ["Agent Framework separates agents (judgement) from workflows (explicit control).",
    "Executors plus conditional edges make routing testable without a model.",
    "Checkpoints make long workflows resumable."],
   """flowchart TD
  I["Ticket"] --> T["Triage executor"]
  T -- "refund and amount at most 50" --> A["AutoRefund executor"]
  T -- "otherwise" --> E["Escalate executor"]
  A --> O["yield_output"]
  E --> O
  T -.-> C["Checkpoint storage"]
  A -.-> C
  E -.-> C""",
   "Flowchart: a ticket enters the Triage executor; a conditional edge sends small refunds to AutoRefund and everything else to Escalate; both yield workflow output, and each step writes to checkpoint storage.")))
