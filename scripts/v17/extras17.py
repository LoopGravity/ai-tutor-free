"""v17 extras: Kirisando's 24-link list, verified 23 Nov 2026. Clean URLs only; no affiliate tracking."""

SRC = (
    "Kirisando (@kirisando), list of 24 'free' AI resources (X post, "
    "https://x.com/kirisando/status/2124655056309936233), posted 23 Nov 2026 00:03 UTC "
    "(22 Nov 2026, 7:03 PM America/New_York). Links 15–24 were Impact affiliate short links "
    "(imp.i384100.net). Verified against GitHub, Coursera, Claude Academy, DeepLearning.AI "
    "and Microsoft Learn on 23 Nov 2026."
)

CHECKED_ON = "2026-11-23"
POST_URL = "https://x.com/kirisando/status/2124655056309936233"

ADDENDA = [
    "The 23 Nov 2026 Kirisando post presented these 24 items as 'free' with 'total cost: $0'. Links 15–24 were Impact affiliate tracking redirects (imp.i384100.net → Coursera with click IDs). The Atlas uses only the clean, direct URLs, with no affiliate parameters.",
    "That '$0' claim does not hold for the Coursera items. The Real-World AI with Claude specialization page states you cannot take it for free (certificate or full access is paid; financial aid may be available). The other Coursera courses use Coursera's usual paid Certificate experience, sometimes with a paid 'Full Course, No Certificate' option. Official Anthropic training for several of the same topics is free on Claude Academy (academy.claude.com), and that is the URL the Atlas lists.",
    "Quoted lines the post attributes to Dario Amodei (junior-lawyer / analyst / consultant work, and the advice 'obviously, learning to use AI') were not found verbatim in a primary transcript or interview. Related, but not identical, wording appears in Axios (28 May 2025) and the CBS 60 Minutes transcript (16 Nov 2025). The Atlas treats the post's quoted lines as an unverified paraphrase and does not invent a source. The post's 95%/5% closer is the post's framing, not a sourced Dario quote.",
]

# Framework text replacements (idempotent: applied only when the old wording is still present).
FW_LESSON_OLD = "CrewAI and AutoGen (role-based and conversational multi-agent)"
FW_LESSON_NEW = "CrewAI (role-based multi-agent) and Microsoft Agent Framework (the successor to AutoGen, whose GitHub repository is archived)"
FW_TOPIC_OLD = "CrewAI and AutoGen focus on role-based or conversational multi-agent setups, smolagents on minimal code-writing agents, and LlamaIndex on data-centric workflows and query engines."
FW_TOPIC_NEW = (
    "CrewAI is a role-based multi-agent framework. Microsoft AutoGen's GitHub repository is archived "
    "and is now historical reference only; Microsoft Agent Framework is the documented successor. "
    "smolagents focuses on minimal code-writing agents, and LlamaIndex on data-centric workflows and query engines."
)

S5_TEXT = (
    "CrewAI is a maintained open-source Python framework (Crews and Flows) for role-based multi-agent setups; "
    "it is a framework, not a course. Microsoft AutoGen is also a framework, but its GitHub repository is archived "
    "and the README says it is no longer maintained, will not receive bug or security fixes, and should not be used "
    "for new production work. Hugging Face smolagents keeps agents small and code-centric. LlamaIndex focuses on "
    "data-centric workflows and query engines."
)
S6 = {
    "id": "g-frameworks-t1-s6",
    "title": "Microsoft Agent Framework (AutoGen successor)",
    "text": (
        "Microsoft Learn presents Microsoft Agent Framework as the direct successor to AutoGen and Semantic Kernel, "
        "combining AutoGen's agent abstractions with enterprise session, middleware and telemetry features, plus "
        "graph-based workflows. A 1.0 announcement was published on the Microsoft Agent Framework blog on 3 Apr 2026. "
        "The AutoGen README points at this successor. A fetch of github.com/microsoft/agent-framework from this build "
        "environment on 23 Nov 2026 returned 404, so the Atlas links the public Microsoft Learn overview rather than a "
        "GitHub URL that could not be confirmed as public from here."
    ),
}

# Existing Library / #/free entries to refresh in place (by URL).
NOTE_UPDATES = {
    "https://github.com/microsoft/ai-agents-for-beginners": (
        "Microsoft's MIT-licensed course of 18 lessons for getting started building AI agents, with code samples that "
        "now use Microsoft Agent Framework and Microsoft Foundry. The official description still says 18 lessons, and "
        "the repo was last pushed on 17 Nov 2026, 4:24 AM America/New_York (80,795 stars on 23 Nov 2026). It is a "
        "structured beginner-to-intermediate track, already in this Library."
    ),
    "https://github.com/dair-ai/Prompt-Engineering-Guide": (
        "Source repository of the Prompt Engineering Guide: guides, papers, lessons and notebooks on prompt and "
        "context engineering, RAG and agents. MIT license. The rendered site (promptingguide.ai) is already a resource "
        "on the Prompt & Context Engineering lesson, so this repo stays in the Library only. Last push was 11 Mar 2026, "
        "4:09 PM America/New_York (80,304 stars on 23 Nov 2026), so the repo itself looks stale even though the site is "
        "still the better reading copy."
    ),
}
FREE_WHY_UPDATES = {
    "https://huggingface.co/learn/agents-course/unit0/introduction": (
        "Free, self-paced Hugging Face course on agent fundamentals, tools, and frameworks (smolagents, LlamaIndex, "
        "LangGraph), with a final agent project. The accompanying GitHub repo (huggingface/agents-course, Apache-2.0, "
        "last pushed 16 Nov 2026, 7:53 PM America/New_York) is actively maintained. Certification is also free: a "
        "fundamentals certificate after Unit 1 and at least 80% on the quiz, and a certificate of completion after Unit 1, "
        "one use-case assignment, and a Unit 4 agent that scores 30% or higher on a GAIA benchmark subset. These are "
        "course certificates, not an accredited degree."
    ),
}

# New Library items: (group, title, by, url, kind, cost, note, lessons, postLabel, labelNote, badge)
LIB_NEW = [
    (
        "Repos",
        "anthropics/prompt-eng-interactive-tutorial",
        "Anthropic",
        "https://github.com/anthropics/prompt-eng-interactive-tutorial",
        "repo",
        "Free",
        "Official nine-chapter interactive prompting tutorial (plus an appendix), as Jupyter notebooks and a Google Sheets version. It walks from basic prompt structure through tool use and RAG, using Claude. The GitHub repo has no SPDX license filed (license metadata was empty on 23 Nov 2026). Last push 28 Aug 2026, 1:31 AM America/New_York (39,665 stars that day). A good hands-on start; some examples still name Claude 3 Haiku. Needs an Anthropic API key to run the notebooks.",
        ["e-prompt"],
        "Anthropic prompt engineering interactive tutorial",
        "",
        "",
    ),
    (
        "Repos",
        "anthropics/claude-cookbooks",
        "Anthropic",
        "https://github.com/anthropics/claude-cookbooks",
        "repo",
        "Free",
        "Anthropic's MIT-licensed notebook collection for building with Claude: classification, RAG, summarization, tool use, multimodal, sub-agents, evals, prompt caching, and cost/latency tips. The repo was renamed from anthropics/anthropic-cookbook (same repository id); use this URL. Actively maintained (last push 20 Nov 2026, 5:16 PM America/New_York; 55,071 stars on 23 Nov 2026). A few README links still use the old path name.",
        ["e-prompt", "e-api"],
        "Anthropic cookbook",
        "The post linked github.com/anthropics/anthropic-cookbook, which redirects to claude-cookbooks.",
        "",
    ),
    (
        "Repos",
        "microsoft/generative-ai-for-beginners",
        "Microsoft",
        "https://github.com/microsoft/generative-ai-for-beginners",
        "repo",
        "Free",
        "Microsoft Cloud Advocates' MIT-licensed course. The official README heading is '21 Lessons, Get Started Building with Generative AI' — the post's '21 lessons' claim matches that heading. The lesson table lists Course Setup (00) plus lessons 01–21 (responsible use, prompting, chat and search apps, function calling, RAG, agents, fine-tuning, SLMs, Mistral and Meta models). Python and TypeScript samples. Last push 18 Nov 2026, 10:43 PM America/New_York (124,038 stars on 23 Nov 2026). Actively maintained.",
        ["e-prompt", "e-agents"],
        "Generative AI for Beginners (21 lessons)",
        "",
        "",
    ),
    (
        "Repos",
        "openai/openai-cookbook",
        "OpenAI",
        "https://github.com/openai/openai-cookbook",
        "repo",
        "Free",
        "OpenAI's MIT-licensed cookbook of API recipes (prompting, function calling, assistants, evals, RAG patterns and more). The canonical rendered site is cookbook.openai.com. Actively maintained (last push 22 Nov 2026, 8:37 PM America/New_York; 77,421 stars on 23 Nov 2026). Needs an OpenAI API key to run the notebooks. Use this as a recipe book, not a linear course.",
        ["e-api"],
        "OpenAI Cookbook",
        "",
        "",
    ),
    (
        "Repos",
        "karpathy/nn-zero-to-hero",
        "Andrej Karpathy",
        "https://github.com/karpathy/nn-zero-to-hero",
        "repo",
        "Free",
        "Companion notebooks for Karpathy's Neural Networks: Zero to Hero lecture series: micrograd, makemore (parts 1–5), Let's build GPT, and the GPT tokenizer. MIT license. The videos are free on YouTube. The repo itself was last pushed 18 Aug 2024, 8:16 AM America/New_York (25,935 stars on 23 Nov 2026), so it is a stable lecture companion rather than a living course. Individual lecture repos (micrograd, nanoGPT, minbpe) are already attached to Atlas lessons; this is the series hub.",
        ["m-pytorch", "m-transformer", "e-tok"],
        "NN Zero to Hero (Karpathy)",
        "",
        "",
    ),
    (
        "Repos",
        "crewAIInc/crewAI",
        "CrewAI",
        "https://github.com/crewAIInc/crewAI",
        "repo",
        "Free",
        "This is a framework, not a course: a MIT-licensed open-source Python library for role-based multi-agent setups (Crews and Flows). Docs live at docs.crewai.com. Actively maintained (last push 23 Nov 2026, 1:12 AM America/New_York; 61,186 stars that day). CrewAI also sells a commercial AMP / Control Plane and has separate courses at learn.crewai.com, which are not this repository.",
        ["g-frameworks", "g-multi"],
        "CrewAI",
        "The post listed this under free courses; it is a framework repository.",
        "",
    ),
    (
        "Repos",
        "microsoft/autogen",
        "Microsoft",
        "https://github.com/microsoft/autogen",
        "repo",
        "Archived (read-only)",
        "This is a framework, not a course, and it is archived. The README CAUTION says AutoGen is no longer maintained, will not receive bug or security fixes, is historical/reference only, and should not be used for new production work. Last push 12 Nov 2026, 5:19 AM America/New_York (61,963 stars on 23 Nov 2026). Microsoft Learn presents Microsoft Agent Framework as the successor (see the Guide in this Library). Do not start a new project here.",
        ["g-frameworks"],
        "AutoGen",
        "The post listed this under free courses; it is an archived framework repository.",
        "Archived — superseded by Microsoft Agent Framework",
    ),
    (
        "Repos",
        "Shubhamsaboo/awesome-llm-apps",
        "Shubham Saboo",
        "https://github.com/Shubhamsaboo/awesome-llm-apps",
        "repo",
        "Free",
        "A collection of hand-built AI agent, agent-skill and RAG app templates, Apache-2.0 licensed. The README says 100+ apps (the post said 'hundreds', which overstates the README's own figure). Last push 18 Nov 2026, 12:25 AM America/New_York (145,451 stars on 23 Nov 2026). Useful for project ideas and reading other people's wiring; it is not a course and quality varies by template.",
        ["e-agents"],
        "Awesome LLM Apps",
        "The post said 'hundreds' of apps; the README says 100+.",
        "",
    ),
    (
        "Repos",
        "GoogleCloudPlatform/generative-ai",
        "Google Cloud",
        "https://github.com/GoogleCloudPlatform/generative-ai",
        "repo",
        "Free",
        "Sample notebooks and code for Generative AI on Google Cloud (Gemini and Vertex / Agent Platform). Apache-2.0, last push 20 Nov 2026, 1:57 PM America/New_York (17,979 stars on 23 Nov 2026). The README says this is demonstrative, not an officially supported Google product. Study only: Gemini/Vertex-specific. Not a general agents course.",
        ["e-api"],
        "Google Cloud generative-ai samples",
        "",
        "Study only: Gemini/Vertex-specific",
    ),
    (
        "Guides",
        "Claude Academy (official course catalog)",
        "Anthropic",
        "https://academy.claude.com/courses",
        "guide",
        "Free",
        "Anthropic's official learning site. The FAQ says Claude Academy is free: you can browse without signing in, and a free Claude account saves progress and unlocks completion badges. No paid Claude plan is required. This is the current home for Anthropic courses (the older anthropics/courses GitHub repo was archived on 15 Sep 2026, and anthropic.skilljar.com is scheduled to close in early December 2026). Start here instead of the Coursera affiliate links in the post.",
        ["e-prompt", "g-harness"],
        "Anthropic courses",
        "The post linked the archived github.com/anthropics/courses repo. Official courses now live here.",
        "",
    ),
    (
        "Guides",
        "Building with the Claude API (Claude Academy)",
        "Anthropic",
        "https://academy.claude.com/courses/building-with-the-claude-api",
        "guide",
        "Free",
        "Official Anthropic course (67 lessons, 8 quizzes, about 9 hours) covering API fundamentals, prompt engineering and evals, tool use, MCP, RAG, Claude Code, computer use, and agentic workflows. Free on Claude Academy with a completion badge. A Coursera edition of the same content exists (coursera.org/learn/building-with-the-claude-api) with paid certificate / interactive extras; the post linked that edition through an affiliate short link. Use this official free URL.",
        ["e-api", "g-mcp"],
        "Building with the Claude API",
        "The post used an Impact affiliate link to the Coursera edition. The official course is free here.",
        "",
    ),
    (
        "Guides",
        "Model Context Protocol: Advanced topics (Claude Academy)",
        "Anthropic",
        "https://academy.claude.com/courses/model-context-protocol-advanced-topics",
        "guide",
        "Free",
        "Official Anthropic course (11 lessons, about 1.5 hours) on production MCP features: sampling, log and progress notifications, roots, JSON message types, STDIO vs StreamableHTTP transports, and state/scaling trade-offs. Free on Claude Academy. The Coursera edition (coursera.org/learn/model-context-protocol-advanced-topics) is a paid-certificate packaging of the same material; the post linked it through an affiliate short link. Use this official free URL.",
        ["g-mcp"],
        "MCP: Advanced Topics",
        "The post used an Impact affiliate link to the Coursera edition. The official course is free here.",
        "",
    ),
    (
        "Guides",
        "Claude Code 101 (Claude Academy)",
        "Anthropic",
        "https://academy.claude.com/courses/claude-code-101",
        "guide",
        "Free",
        "Official Anthropic introductory course on Claude Code (12 lessons, about 1.5 hours, completion badge). Free on Claude Academy. A stronger next step on the same site is 'Claude Code in action'. Prefer this official free path over third-party Coursera listings unless you specifically want Dr. Jules White's paid Coursera course in this Library.",
        ["g-harness"],
        "Claude Code",
        "The post's Claude Code item was an affiliate link to a paid Coursera course by Dr. Jules White, not this official Academy course.",
        "",
    ),
    (
        "Guides",
        "Microsoft Agent Framework overview",
        "Microsoft",
        "https://learn.microsoft.com/en-us/agent-framework/overview/",
        "guide",
        "Free",
        "Microsoft Learn overview of Microsoft Agent Framework (agents, a batteries-included harness, graph workflows, and integrations). The docs say it is the direct successor to AutoGen and Semantic Kernel, created by the same teams. Migration guides from AutoGen and Semantic Kernel are linked from this page. The 1.0 announcement is on the Microsoft Agent Framework blog (3 Apr 2026). Use this, not the archived AutoGen repo, to start a new project. (github.com/microsoft/agent-framework returned 404 from this build environment on 23 Nov 2026, so the Atlas does not link that GitHub URL.)",
        ["g-frameworks"],
        "AutoGen",
        "The post listed AutoGen. This official overview is the documented successor.",
        "",
    ),
    (
        "Guides",
        "Claude Code: Software Engineering with Generative AI Agents",
        "Dr. Jules White (Coursera)",
        "https://www.coursera.org/learn/claude-code",
        "course",
        "Paid (Coursera certificate)",
        "A Coursera course by Dr. Jules White (6 modules, about 5 hours) on using Claude Code in software engineering: big prompts, Best-of-N, CLAUDE.md, reusable commands, git worktrees, sub-agents, and multimodal prompts. It is not an official Anthropic Academy course. Coursera access for a certificate is paid; the syllabus also says the exercises require a paid subscription that includes Claude Code. Listed honestly as paid, because the post called it free via an affiliate link. Prefer Claude Code 101 on Claude Academy if you want a free official start.",
        ["g-harness"],
        "Claude Code: Software Engineering with Generative AI Agents",
        "The post used an Impact affiliate link and called this free. It is a paid Coursera course and needs a paid Claude Code plan for the exercises.",
        "",
    ),
    (
        "Guides",
        "DeepLearning.AI Short Courses catalog",
        "DeepLearning.AI",
        "https://www.deeplearning.ai/courses?types=short_course",
        "guide",
        "Free",
        "DeepLearning.AI's official knowledge base says Short Courses are free to take. They do not include an official certificate; a completion Accomplishment is for Pro subscribers. The catalog mixes lengths — they are not only the 'one-hour' courses the post described. The older deeplearning.ai/short-courses URL now redirects into this courses catalog. Several individual DeepLearning.AI courses were already in the Atlas; this is the catalog itself.",
        ["e-agents"],
        "DeepLearning.AI short courses",
        "The post called these free one-hour courses. They are free to take, but not all are one hour, and certificates are not included.",
        "",
    ),

]

# New #/free catalogue entries (clean URLs only).
FREE_NEW = [
    dict(
        topic="RAG & agents",
        title="Claude Academy course catalog",
        provider="Anthropic",
        url="https://academy.claude.com/courses",
        level="intro",
        why="Anthropic's official, free course catalog (Claude, Claude Code, MCP, the API, and AI fluency). The FAQ confirms it is free with a free Claude account for saved progress and completion badges. Use this instead of the post's Coursera affiliate links.",
        lessons=["e-prompt", "g-harness"],
    ),
    dict(
        topic="LLMs & generative AI",
        title="Building with the Claude API",
        provider="Anthropic (Claude Academy)",
        url="https://academy.claude.com/courses/building-with-the-claude-api",
        level="intermediate",
        why="Free official 67-lesson course on the Claude API, prompting, evals, tool use, MCP, RAG and agentic workflows. The Coursera edition of this material is paid; this Academy URL is the clean free version.",
        lessons=["e-api", "g-mcp"],
    ),
    dict(
        topic="RAG & agents",
        title="Introduction to Model Context Protocol",
        provider="Anthropic (Claude Academy)",
        url="https://academy.claude.com/courses/introduction-to-model-context-protocol",
        level="intro",
        why="Free official introductory MCP course (10 lessons, about 1 hour, completion badge) on Claude Academy. A solid first pass before the Advanced topics course.",
        lessons=["g-mcp"],
    ),
    dict(
        topic="RAG & agents",
        title="Model Context Protocol: Advanced topics",
        provider="Anthropic (Claude Academy)",
        url="https://academy.claude.com/courses/model-context-protocol-advanced-topics",
        level="intermediate",
        why="Free official 11-lesson course on production MCP: sampling, notifications, roots, and STDIO vs StreamableHTTP. The post linked a Coursera affiliate URL for the same title; use this official free page.",
        lessons=["g-mcp"],
    ),
    dict(
        topic="RAG & agents",
        title="Claude Code 101",
        provider="Anthropic (Claude Academy)",
        url="https://academy.claude.com/courses/claude-code-101",
        level="intro",
        why="Free official 12-lesson introduction to Claude Code, with a completion badge. Prefer this over the post's paid Coursera Claude Code listing if you want a no-cost official start.",
        lessons=["g-harness"],
    ),
    dict(
        topic="LLMs & generative AI",
        title="Generative AI for Beginners (21 lessons)",
        provider="Microsoft",
        url="https://github.com/microsoft/generative-ai-for-beginners",
        level="intro",
        why="Free MIT-licensed 21-lesson course from Microsoft Cloud Advocates (the '21 lessons' claim is in the official README), with Python and TypeScript samples. Actively maintained as of 18 Nov 2026.",
        lessons=["e-prompt", "e-agents"],
    ),
    dict(
        topic="LLMs & generative AI",
        title="DeepLearning.AI Short Courses catalog",
        provider="DeepLearning.AI",
        url="https://www.deeplearning.ai/courses?types=short_course",
        level="intro",
        why="DeepLearning.AI's official knowledge base says Short Courses are free to take. They do not include an official certificate; a completion Accomplishment is for Pro subscribers. The catalog is a mix of lengths (not only 'one-hour' courses, which is how the post described them). The older /short-courses URL now redirects into this courses catalog. Individual DeepLearning.AI courses already appear elsewhere in this list.",
        lessons=["e-agents"],
    ),
    dict(
        topic="Python & foundations",
        title="Neural Networks: Zero to Hero",
        provider="Andrej Karpathy",
        url="https://github.com/karpathy/nn-zero-to-hero",
        level="intermediate",
        why="Free lecture series and companion notebooks that build a tiny autograd engine, then a GPT, from scratch. The repo last moved in August 2024, but the videos remain the standard hands-on path into the math the Atlas ML lessons teach.",
        lessons=["m-pytorch", "m-transformer"],
    ),
    dict(
        topic="LLMs & generative AI",
        title="Anthropic prompt engineering interactive tutorial",
        provider="Anthropic",
        url="https://github.com/anthropics/prompt-eng-interactive-tutorial",
        level="intro",
        why="Free official nine-chapter prompting tutorial (Jupyter or Google Sheets). No SPDX license was filed on the repo when checked on 23 Nov 2026. Needs an Anthropic API key to run the notebooks.",
        lessons=["e-prompt"],
    ),
]

# Lesson resources to attach (only if the lesson does not already have that URL).
def R(title, url, level, why):
    return dict(title=title, url=url, level=level, why=why)

EXISTING_ADD = {
    "e-prompt": [
        R("Anthropic prompt engineering interactive tutorial", "https://github.com/anthropics/prompt-eng-interactive-tutorial", "intro",
          "Official nine-chapter interactive tutorial (notebooks and a Google Sheets version) that builds prompting skill from basic structure through tool use and RAG, using Claude."),
        R("Claude Cookbooks (Anthropic)", "https://github.com/anthropics/claude-cookbooks", "intermediate",
          "Actively maintained MIT-licensed notebooks for Claude: classification, RAG, tool use, multimodal, sub-agents, evals, prompt caching and cost/latency work. Renamed from anthropic-cookbook."),
    ],
    "e-api": [
        R("OpenAI Cookbook", "https://github.com/openai/openai-cookbook", "intermediate",
          "OpenAI's maintained MIT-licensed recipe collection, also rendered at cookbook.openai.com. Use it as a working-API pattern book; you need an OpenAI API key to run the notebooks."),
        R("Building with the Claude API (Claude Academy)", "https://academy.claude.com/courses/building-with-the-claude-api", "intermediate",
          "Free official Anthropic course (67 lessons) on the Claude API, prompting, evals, tool use, MCP, RAG, Claude Code and agentic workflows. Prefer this URL over the paid Coursera edition."),
        R("Google Cloud generative-ai samples (study only)", "https://github.com/GoogleCloudPlatform/generative-ai", "intermediate",
          "Study only: Gemini/Vertex-specific. Apache-2.0 sample notebooks for Generative AI on Google Cloud. Demonstrative, not an officially supported Google product."),
    ],
    "g-mcp": [
        R("Introduction to Model Context Protocol (Claude Academy)", "https://academy.claude.com/courses/introduction-to-model-context-protocol", "intro",
          "Free official Anthropic introductory course on MCP (10 lessons, about 1 hour) — a clean first pass at the protocol before the advanced topics course."),
        R("Model Context Protocol: Advanced topics (Claude Academy)", "https://academy.claude.com/courses/model-context-protocol-advanced-topics", "intermediate",
          "Free official Anthropic course on production MCP features: sampling, notifications, roots, and STDIO versus StreamableHTTP. Use this official URL, not the Coursera affiliate listing."),
    ],
    "g-harness": [
        R("Claude Code 101 (Claude Academy)", "https://academy.claude.com/courses/claude-code-101", "intro",
          "Free official Anthropic introduction to Claude Code (12 lessons, completion badge). The current official starting point, rather than third-party paid Coursera listings."),
        R("Claude Code: Software Engineering with Generative AI Agents (Coursera)", "https://www.coursera.org/learn/claude-code", "intermediate",
          "Paid Coursera course by Dr. Jules White on CLAUDE.md, reusable commands, Best-of-N, worktrees and sub-agents. Certificate access is paid, and the syllabus requires a paid Claude Code subscription for the exercises."),
    ],
    "g-frameworks": [
        R("Microsoft Agent Framework overview", "https://learn.microsoft.com/en-us/agent-framework/overview/", "intermediate",
          "Microsoft Learn overview of the documented successor to AutoGen and Semantic Kernel, including agents, a harness, workflows and migration guides. Use this instead of the archived AutoGen repository."),
        R("CrewAI (framework repository)", "https://github.com/crewAIInc/crewAI", "intermediate",
          "Maintained MIT-licensed Python framework for role-based multi-agent Crews and Flows. This is a framework, not a course; docs are at docs.crewai.com."),
    ],
    "g-multi": [
        R("CrewAI (framework repository)", "https://github.com/crewAIInc/crewAI", "intermediate",
          "Open-source Python framework for coordinating role-based agent crews and explicit Flows. Use it when you actually want this programming model, not as a generic 'free course'."),
    ],
    "e-agents": [
        R("Generative AI for Beginners (Microsoft, 21 lessons)", "https://github.com/microsoft/generative-ai-for-beginners", "intro",
          "Free MIT-licensed 21-lesson Microsoft course whose official README confirms the '21 lessons' count, including a dedicated AI Agents lesson with Python and TypeScript samples."),
        R("Awesome LLM Apps (project templates)", "https://github.com/Shubhamsaboo/awesome-llm-apps", "intermediate",
          "A large Apache-2.0 collection of hand-built agent and RAG app templates (the README says 100+, not 'hundreds'). Useful for project ideas; quality varies and it is not a course."),
        R("DeepLearning.AI Short Courses catalog", "https://www.deeplearning.ai/courses?types=short_course", "intro",
          "DeepLearning.AI Short Courses are free to take (no official certificate; an Accomplishment is for Pro subscribers). Use the official catalog; the older /short-courses URL now redirects here."),
    ],
    "m-pytorch": [
        R("Neural Networks: Zero to Hero (Karpathy)", "https://github.com/karpathy/nn-zero-to-hero", "intermediate",
          "Companion notebooks for Karpathy's free lecture series, starting with micrograd (a tiny autograd engine) and building up to a GPT. The repo is a stable 2024 companion, not a living course."),
    ],
    "m-transformer": [
        R("Neural Networks: Zero to Hero (Karpathy)", "https://github.com/karpathy/nn-zero-to-hero", "intermediate",
          "Includes the 'Let's build GPT' and tokenizer lectures with notebooks. Individual Karpathy repos are already on this lesson; this is the series hub."),
    ],
    "e-tok": [
        R("Neural Networks: Zero to Hero (Karpathy)", "https://github.com/karpathy/nn-zero-to-hero", "intermediate",
          "The series ends with a lecture and notebook on building a GPT tokenizer, which is the right companion to this lesson's BPE and embedding material."),
    ],
}

# Items looked at and not added as Atlas 'free' or start-here resources.
DROPPED = [
    dict(n=2, title="anthropics/courses (GitHub)", url="https://github.com/anthropics/courses",
         reason="The repository exists but was archived by Anthropic on 15 Sep 2026 and is read-only. It still contains five historical courses (API fundamentals, the prompt-engineering tutorial, real-world prompting, prompt evaluations, tool use), often using Claude 3 Haiku. Official courses now live at Claude Academy, which the Atlas lists instead."),
    dict(n="15–17, 21", title="Real-World AI with Claude specialization and its three courses",
         url="https://www.coursera.org/specializations/real-world-ai-for-everyone",
         reason="Clean URLs: coursera.org/learn/ai-for-everyone-ai-fundamentals-with-claude, .../ai-for-everyone-ai-automation-with-claude, .../ai-for-everyone-ai-collaboration-with-claude, and the specialization page. Offered by Advancing Women in Tech (AWIT); sponsored by Anthropic and 1Password; taught by former Anthropic manager Dan Mellott and others. The specialization FAQ states you cannot take it for free. Beginner consumer/career fluency, not an engineering deep dive. Official free Anthropic training is on Claude Academy."),
    dict(n=20, title="Teaching AI Fluency (Coursera)", url="https://www.coursera.org/learn/teaching-ai-fluency",
         reason="Aimed at faculty, instructional designers and educational leaders (4D / AI Fluency framework). Coursera certificate access is paid. A free official course with the same title is at academy.claude.com/courses/teaching-ai-fluency. Skipped for the engineering Library because the audience is educators; the free Academy URL is recorded here so nobody needs the affiliate Coursera link."),
    dict(n=22, title="Claude AI for Marketing", url="https://www.coursera.org/learn/claude-ai-for-marketing",
         reason="Third-party Coursera course by Anton Voroniuk, part of a Generative AI for Digital Marketing specialization (related listings are from SkillsBooster Academy). Not an official Anthropic course. Paid certificate access. Marketing-focused and low leverage for an agentic-AI field engineer."),
    dict(n=23, title="Claude From Zero", url="https://www.coursera.org/learn/claude",
         reason="Third-party Coursera course by Noah Gift (and one other instructor), listed as part of a Rust for Data Engineering specialization. Not official Anthropic training. Paid certificate access. A short Claude Code intro exists, but Claude Academy's Claude Code 101 is the free official alternative."),
    dict(n=24, title="Claude Code Coursera listing as a 'free' course", url="https://www.coursera.org/learn/claude-code",
         reason="Not skipped entirely: it is in the Library as a paid course (Dr. Jules White). It is not in the #/free catalogue, because Coursera certificate access is paid and the syllabus requires a paid Claude Code subscription. The post's 'free' / '$0' claim is wrong."),
]

ALREADY = [
    dict(n=5, title="microsoft/ai-agents-for-beginners", url="https://github.com/microsoft/ai-agents-for-beginners",
         where="Library Repos, and resources on e-agents and g-frameworks. Note refreshed in v17 (18 lessons, Agent Framework samples, last push 17 Nov 2026)."),
    dict(n=6, title="Hugging Face AI Agents Course", url="https://huggingface.co/learn/agents-course/unit0/introduction",
         where="#/free and a g-frameworks resource. Why-text refreshed in v17 to record the free certification path (Unit 1 quiz at 80%, and the Unit 4 GAIA 30% completion certificate)."),
    dict(n=9, title="dair-ai/Prompt-Engineering-Guide", url="https://github.com/dair-ai/Prompt-Engineering-Guide",
         where="Library Repos; promptingguide.ai already on e-prompt. Note refreshed in v17 to record that the repo last moved on 11 Mar 2026."),
    dict(n=10, title="Karpathy lecture pieces", url="https://github.com/karpathy/nn-zero-to-hero",
         where="micrograd, nanoGPT and minbpe were already lesson resources. The series hub repo is new in the Library and #/free in v17."),
    dict(n=14, title="Individual DeepLearning.AI courses", url="https://www.deeplearning.ai/courses?types=short_course",
         where="Several individual DeepLearning.AI courses were already in #/free or as lesson resources. The Short Courses catalog itself is new in v17."),
]

DARIO = dict(
    status="unverified paraphrase",
    post_claim="The post presents quoted sentences as Dario Amodei's words: AI doing junior lawyer, analyst and consultant jobs, and the advice 'obviously, learning to use AI'. It also frames a 95%/5% closer around that advice.",
    found=[
        dict(source="Axios, 28 May 2025", url="https://www.axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic",
             note="Reports Amodei saying AI could wipe out half of entry-level white-collar jobs and spike unemployment to 10–20% in the next 1–5 years. Related theme, not the post's verbatim lines."),
        dict(source="CBS 60 Minutes / Anderson Cooper transcript, 16 Nov 2025", url="https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-warning-of-ai-potential-dangers-60-minutes-transcript/",
             note="Cooper quotes the 50% / 10–20% line; Amodei says that for entry-level consultants, lawyers and financial professionals, a lot of what they do is already something AI models are quite good at. Close topic, still not the post's quoted wording."),
    ],
    not_found="The exact advice 'obviously, learning to use AI' was not found in a primary transcript or interview checked for this batch. The 95%/5% closer is the post's framing, not a sourced Dario quote. No source is invented.",
)

# Per-link verification table (1–24) for docs/kirisando_verification.json and the parent report.
LINKS = [
    dict(n=1, name="Prompt engineering interactive tutorial", url="https://github.com/anthropics/prompt-eng-interactive-tutorial", publisher="Anthropic",
         free="Free (repo; no SPDX license filed). API key needed to run notebooks.", maintained="Yes, but last push 28 Aug 2026 (1:31 AM America/New_York).",
         in_atlas_before="No", action="Added to Library Repos and #/free; attached to e-prompt."),
    dict(n=2, name="anthropics/courses (archived GitHub repo)", url="https://github.com/anthropics/courses", publisher="Anthropic",
         free="Repo is free to read; archived 15 Sep 2026.", maintained="No (archived, read-only).",
         in_atlas_before="No", action="Skipped as a living resource. Official catalog added instead: academy.claude.com/courses."),
    dict(n=3, name="Claude Cookbooks (renamed from anthropic-cookbook)", url="https://github.com/anthropics/claude-cookbooks", publisher="Anthropic",
         free="Free (MIT).", maintained="Yes (last push 20 Nov 2026, 5:16 PM America/New_York).",
         in_atlas_before="No", action="Added under the new name. Attached to e-prompt and e-api."),
    dict(n=4, name="Generative AI for Beginners (21 lessons)", url="https://github.com/microsoft/generative-ai-for-beginners", publisher="Microsoft",
         free="Free (MIT). Official README confirms 21 lessons.", maintained="Yes (last push 18 Nov 2026, 10:43 PM America/New_York).",
         in_atlas_before="No", action="Added to Library Repos and #/free; attached to e-prompt and e-agents."),
    dict(n=5, name="AI Agents for Beginners (18 lessons)", url="https://github.com/microsoft/ai-agents-for-beginners", publisher="Microsoft",
         free="Free (MIT). Official description confirms 18 lessons.", maintained="Yes (last push 17 Nov 2026, 4:24 AM America/New_York).",
         in_atlas_before="Yes (Library; e-agents, g-frameworks).", action="Note refreshed (Agent Framework samples, date, stars). Not duplicated."),
    dict(n=6, name="Hugging Face AI Agents Course", url="https://huggingface.co/learn/agents-course/unit0/introduction", publisher="Hugging Face",
         free="Free, including course certificates (fundamentals: Unit 1 + 80% quiz; completion: Unit 1 + a use-case + Unit 4 GAIA subset at 30%+). Not an accredited degree.",
         maintained="Yes (repo last push 16 Nov 2026, 7:53 PM America/New_York).",
         in_atlas_before="Yes (#/free and g-frameworks).", action="Why-text updated with the free certification details. GitHub repo not added as a second Library item."),
    dict(n=7, name="Google Cloud generative-ai samples", url="https://github.com/GoogleCloudPlatform/generative-ai", publisher="Google Cloud",
         free="Free (Apache-2.0).", maintained="Yes (last push 20 Nov 2026, 1:57 PM America/New_York).",
         in_atlas_before="No", action="Added to Library with badge 'Study only: Gemini/Vertex-specific'; attached to e-api."),
    dict(n=8, name="OpenAI Cookbook", url="https://github.com/openai/openai-cookbook", publisher="OpenAI",
         free="Free (MIT). Rendered at cookbook.openai.com. Needs an OpenAI API key to run.",
         maintained="Yes (last push 22 Nov 2026, 8:37 PM America/New_York).",
         in_atlas_before="No", action="Added to Library Repos; attached to e-api."),
    dict(n=9, name="Prompt Engineering Guide", url="https://github.com/dair-ai/Prompt-Engineering-Guide", publisher="DAIR.AI",
         free="Free (MIT). Site: promptingguide.ai.", maintained="Repo looks stale (last push 11 Mar 2026, 4:09 PM America/New_York).",
         in_atlas_before="Yes (Library; site already on e-prompt).", action="Note refreshed with the stale-repo date. Not duplicated."),
    dict(n=10, name="Neural Networks: Zero to Hero", url="https://github.com/karpathy/nn-zero-to-hero", publisher="Andrej Karpathy",
         free="Free (MIT); videos are free on YouTube.", maintained="Repo is a stable companion (last push 18 Aug 2024, 8:16 AM America/New_York).",
         in_atlas_before="Partial (micrograd, nanoGPT, minbpe already on lessons).", action="Series hub added to Library and #/free; attached to m-pytorch, m-transformer, e-tok."),
    dict(n=11, name="CrewAI", url="https://github.com/crewAIInc/crewAI", publisher="CrewAI",
         free="Framework is MIT / free; commercial AMP / Control Plane and learn.crewai.com courses are separate.",
         maintained="Yes (last push 23 Nov 2026, 1:12 AM America/New_York).",
         in_atlas_before="Mentioned in g-frameworks, repo not listed.", action="Added to Library as a framework (not a course); attached to g-frameworks and g-multi."),
    dict(n=12, name="Microsoft AutoGen", url="https://github.com/microsoft/autogen", publisher="Microsoft",
         free="Historical source is readable; repo is archived.", maintained="No. README: no longer maintained, no bug or security fixes, do not use for new production work.",
         in_atlas_before="Mentioned in g-frameworks as a current option (stale).",
         action="Added to Library as archived; g-frameworks wording updated; Microsoft Agent Framework Learn overview added and attached instead."),
    dict(n=13, name="Awesome LLM Apps", url="https://github.com/Shubhamsaboo/awesome-llm-apps", publisher="Shubham Saboo",
         free="Free (Apache-2.0). README says 100+ apps, not 'hundreds'.", maintained="Yes (last push 18 Nov 2026, 12:25 AM America/New_York).",
         in_atlas_before="No", action="Added to Library as a project-template repo; attached to e-agents."),
    dict(n=14, name="DeepLearning.AI Short Courses catalog", url="https://www.deeplearning.ai/courses?types=short_course", publisher="DeepLearning.AI",
         free="Short Courses are free to take. No official certificate; Accomplishment is for Pro subscribers. Not all are one-hour courses.",
         maintained="Yes (living catalog). The older deeplearning.ai/short-courses URL redirects into the courses catalog.",
         in_atlas_before="Partial (individual DL.AI courses already listed).", action="Catalog added to #/free with an honest free-status note."),
    dict(n=15, name="AI Fundamentals with Claude", url="https://www.coursera.org/learn/ai-for-everyone-ai-fundamentals-with-claude", publisher="AWIT on Coursera (sponsored by Anthropic and 1Password)",
         free="Not free. Part of a specialization whose FAQ says you cannot take it for free.", maintained="Updated June 2026.",
         in_atlas_before="No", action="Skipped (paywalled beginner fluency). Free official alternative: Claude Academy."),
    dict(n=16, name="AI Automation with Claude", url="https://www.coursera.org/learn/ai-for-everyone-ai-automation-with-claude", publisher="AWIT on Coursera (sponsored by Anthropic)",
         free="Not free (same specialization).", maintained="Part of the June 2026 specialization.",
         in_atlas_before="No", action="Skipped (paywalled). Affiliate short link E0RWXK resolved here; Atlas stores only this clean URL in the verification log."),
    dict(n=17, name="AI Collaboration with Claude", url="https://www.coursera.org/learn/ai-for-everyone-ai-collaboration-with-claude", publisher="AWIT on Coursera (sponsored by Anthropic)",
         free="Not free (same specialization).", maintained="Part of the June 2026 specialization.",
         in_atlas_before="No", action="Skipped (paywalled). Affiliate short link JkRaN2 resolved here."),
    dict(n=18, name="Building with the Claude API", url="https://academy.claude.com/courses/building-with-the-claude-api", publisher="Anthropic (Claude Academy). Coursera edition: Anthropic Academy at coursera.org/learn/building-with-the-claude-api",
         free="Free on Claude Academy. Coursera edition uses paid certificate / interactive extras.", maintained="Yes (official Academy course, 67 lessons).",
         in_atlas_before="No", action="Added the official free Academy URL to Library and #/free; attached to e-api and g-mcp. Coursera affiliate link not used."),
    dict(n=19, name="Model Context Protocol: Advanced Topics", url="https://academy.claude.com/courses/model-context-protocol-advanced-topics", publisher="Anthropic (Claude Academy). Coursera edition at coursera.org/learn/model-context-protocol-advanced-topics",
         free="Free on Claude Academy. Coursera edition is paid-certificate packaging of the same material.", maintained="Yes (official Academy course, 11 lessons).",
         in_atlas_before="No", action="Added the official free Academy URL to Library and #/free; attached to g-mcp."),
    dict(n=20, name="Teaching AI Fluency", url="https://academy.claude.com/courses/teaching-ai-fluency", publisher="Anthropic (Claude Academy). Coursera edition at coursera.org/learn/teaching-ai-fluency",
         free="Free on Claude Academy. Coursera certificate access is paid.", maintained="Yes (Academy course exists).",
         in_atlas_before="No", action="Skipped for the engineering Library (educator audience). Free official URL recorded in the dropped list; Coursera affiliate link not used."),
    dict(n=21, name="Real-World AI with Claude Specialization", url="https://www.coursera.org/specializations/real-world-ai-for-everyone", publisher="AWIT on Coursera (sponsored by Anthropic and 1Password)",
         free="No. The specialization FAQ: 'Can I take the course for free? No, you cannot take this course for free.'", maintained="Last update June 2026.",
         in_atlas_before="No", action="Skipped (paywalled). The post title said 'Real-World AI for Everyone Specialisation' and used affiliate short link AgBqn1."),
    dict(n=22, name="Claude AI for Marketing", url="https://www.coursera.org/learn/claude-ai-for-marketing", publisher="Anton Voroniuk / third-party Coursera (not official Anthropic)",
         free="Paid Coursera certificate access.", maintained="Recently updated May 2026.",
         in_atlas_before="No", action="Skipped (paywalled, third-party, marketing-focused)."),
    dict(n=23, name="Claude From Zero", url="https://www.coursera.org/learn/claude", publisher="Noah Gift (Coursera; part of a Rust for Data Engineering specialization). Not official Anthropic.",
         free="Paid Coursera certificate access.", maintained="Current Coursera listing.",
         in_atlas_before="No", action="Skipped (paywalled, third-party). Official free alternative: Claude Code 101 on Claude Academy."),
    dict(n=24, name="Claude Code: Software Engineering with Generative AI Agents", url="https://www.coursera.org/learn/claude-code", publisher="Dr. Jules White (Coursera). Not official Anthropic Academy.",
         free="Paid (Coursera certificate). Syllabus requires a paid Claude Code subscription for exercises.", maintained="Current Coursera listing (4.7 from 188 reviews when fetched).",
         in_atlas_before="No", action="Added to Library as paid only; attached to g-harness. Not added to #/free. Official free start is Claude Code 101."),
]

GAPS_FILLED = [
    "g-frameworks treated AutoGen as a current open-source option. The repo is archived; the lesson explainer, topic explainer and a new subtopic now state that, and point at Microsoft Agent Framework. The empty CrewAI/AutoGen/smolagents/LlamaIndex subtopic (it had a title and no text) now has an explanation.",
    "Official Claude Academy catalog and the free official API, MCP and Claude Code 101 courses were missing from #/free and the Library.",
    "The Anthropic cookbook URL in the wild had moved to claude-cookbooks; the Atlas now uses the new name.",
    "Karpathy's Zero to Hero series had only piecemeal lecture repos, not the series hub.",
    "CrewAI and AutoGen were discussed as frameworks in a lesson but were not listed as Library repos with an honest 'framework, not a course' / archived note.",
]

GAPS_OPEN = [
    "There is still no dedicated Atlas lesson that is a full Claude Code practicum (CLAUDE.md, skills/slash commands, git worktrees, sub-agents). g-harness covers harness ideas; Claude Academy courses are now attached as resources. A later batch could turn that into a full lesson.",
    "There is still no hands-on Microsoft Agent Framework lesson (only the updated mention in g-frameworks plus the Learn overview). A later batch could add one, using the Learn docs rather than a GitHub URL this environment could not confirm.",
]

AUDIT = [
    ("Kirisando 1: Anthropic prompt engineering interactive tutorial", r"prompt-eng-interactive-tutorial"),
    ("Kirisando 3: Claude Cookbooks (renamed from anthropic-cookbook)", r"claude-cookbooks"),
    ("Kirisando 4: Generative AI for Beginners (21 lessons)", r"generative-ai-for-beginners"),
    ("Kirisando 7: Google Cloud generative-ai samples (study only)", r"study only: gemini/vertex-specific"),
    ("Kirisando 8: OpenAI Cookbook", r"openai-cookbook"),
    ("Kirisando 10: Karpathy NN Zero to Hero hub", r"nn-zero-to-hero"),
    ("Kirisando 11: CrewAI is a framework, not a course", r"crewai"),
    ("Kirisando 12: AutoGen archived; Microsoft Agent Framework successor", r"no longer maintained"),
    ("Kirisando 13: Awesome LLM Apps (100+, not hundreds)", r"awesome-llm-apps"),
    ("Kirisando 14: DeepLearning.AI Short Courses are free to take", r"short courses are free|types=short_course"),
    ("Kirisando 18: Building with the Claude API (Claude Academy)", r"building-with-the-claude-api"),
    ("Kirisando 19: MCP Advanced topics (Claude Academy)", r"model-context-protocol-advanced-topics"),
    ("Kirisando: affiliate tracking disclosure (imp.i384100.net)", r"affiliate"),
    ("Kirisando: Dario Amodei quotes marked unverified paraphrase", r"unverified paraphrase"),
    ("Kirisando: Claude Academy is the official free catalog", r"academy\.claude\.com"),
]

AFFILIATE_NEEDLES = ("imp.i384100.net", "ojrq.net", "irclickid", "irgwc=", "utm_source=impact")
