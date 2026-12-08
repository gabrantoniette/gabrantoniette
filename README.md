<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/motion/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/motion/hero-light.svg">
    <img src="assets/motion/hero-light.svg" width="100%" alt="Gabriel Antoniette, AI Engineer: LLM apps, RAG and evaluation. I build LLM systems that cite their sources, measure themselves and refuse when the evidence isn't there.">
  </picture>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&weight=500&size=21&pause=1200&color=4A7DBF&center=true&vCenter=true&width=680&height=40&lines=AI+engineer+with+3%2B+years+in+data+engineering;LLM+apps%2C+RAG+and+evaluation%2C+tested+in+public;Postgrad+in+Software+Engineering+in+Applied+AI;Everything+I+learn+gets+shipped+in+public" alt="AI engineer with 3+ years in data engineering. LLM apps, RAG and evaluation, tested in public. Postgrad in Software Engineering with Applied AI. Everything I learn gets shipped in public.">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/gabriel-antoniette/">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="Gabriel Antoniette on LinkedIn">
  </a>
  <a href="mailto:gabrantoniette@gmail.com">
    <img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email Gabriel Antoniette">
  </a>
  <img src="https://img.shields.io/badge/Based%20in-Brazil-FFDF00?style=for-the-badge&labelColor=009C3B" alt="Based in Brazil">
  <img src="https://img.shields.io/badge/Open_to-AI_Engineering_roles-4A7DBF?style=for-the-badge" alt="Open to AI engineering roles">
</p>

---

### What I ship

Writing the code is the easy part now. What I care about is the product at the end: an answer someone can check, a cost someone can predict, an agent someone can follow.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/motion/ship-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/motion/ship-light.svg">
    <img src="assets/motion/ship-light.svg" width="100%" alt="What I ship. Answers you can trust: a GraphRAG that checks every citation and refuses weak evidence, 19 of 19 formats, recall@6 from 0.81 to 0.88. The right model per request: a gateway that routes by price, latency or throughput with fallback. Agents you can follow: LangGraph state graphs and MCP agents measured by an eval harness, 3 of 3 scenarios.">
  </picture>
</p>

---

### About

AI engineer with 3+ years in data engineering and analytics. I spent those years making sure data was right before anyone made a decision with it. Now I do the same one layer up, for models.

By day my title is Data Quality Analyst on a Mastercard project, and the work is model evaluation: I find where a production transaction-classification model gets things wrong (accuracy by category, context errors, whether its stated justification holds, regressions over time) and hand refined datasets back to the ML team.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/motion/dayjob-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/motion/dayjob-light.svg">
    <img src="assets/motion/dayjob-light.svg" width="100%" alt="In production on a Mastercard project: 80,000+ records a month standardized and validated, 20,000 transaction batches a week checked before they reach a production classifier, and two Databricks dashboards tracking where the model errs.">
  </picture>
</p>

On my own time I build the other half in public: a GraphRAG that refuses unsupported answers, a gateway that routes each request to the right model, and agent workflows with LangGraph and MCP. Each one ships with tests and the numbers that came out of them, including the ones that went badly.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Gabriel:
    role: str = "AI Engineer: LLM apps, RAG and evaluation"
    day_job: str = "Data Quality Analyst, evaluating a production model (Mastercard project)"
    ships: tuple[str, ...] = ("GraphRAG with answer checks", "LLM routing gateway", "LangGraph + MCP agents")
    evaluates_with: tuple[str, ...] = ("golden sets", "recall@k", "nDCG", "eval harnesses")
    background: tuple[str, ...] = ("3+ years in data engineering and analytics", "Databricks", "Azure", "BI")
    education: tuple[str, ...] = (
        "Technologist Degree (2-year undergraduate): Data Science, FIAP",
        "Postgraduate, in progress: Software Engineering with Applied AI, UNIPDS",
    )
    languages: tuple[str, ...] = ("Portuguese (native)", "English (full professional proficiency)")

    def open_to(self) -> list[str]:
        return ["AI engineering roles"]
```

---

### Stack

<!-- stack:start -->
**AI and Python**

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/LangGraph-7FC8FF?style=flat-square&logo=langgraph&logoColor=black" alt="LangGraph">
  <img src="https://img.shields.io/badge/LangChain-7FC8FF?style=flat-square&logo=langchain&logoColor=black" alt="LangChain">
  <img src="https://img.shields.io/badge/Anthropic_API-D97757?style=flat-square&logo=anthropic&logoColor=white" alt="Anthropic API">
  <img src="https://img.shields.io/badge/MCP-000000?style=flat-square&logo=modelcontextprotocol&logoColor=white" alt="Model Context Protocol">
</p>

**Backend and data**

<p>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Fastify-000000?style=flat-square&logo=fastify&logoColor=white" alt="Fastify">
  <img src="https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white" alt="SQL">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Neo4j-4581C3?style=flat-square&logo=neo4j&logoColor=white" alt="Neo4j">
</p>

**Infrastructure**

<p>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white" alt="Grafana">
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git">
</p>

**Frontend, when the project needs one**

<p>
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React">
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js">
  <img src="https://img.shields.io/badge/Vitest-6E9F18?style=flat-square&logo=vitest&logoColor=white" alt="Vitest">
</p>

**From the data years**

<p>
  <img src="https://img.shields.io/badge/Databricks-FF3621?style=flat-square&logo=databricks&logoColor=white" alt="Databricks">
  <img src="https://img.shields.io/badge/PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=white" alt="PySpark">
  <img src="https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoftazure&logoColor=white" alt="Microsoft Azure">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=&logoColor=white" alt="Amazon Web Services">
  <img src="https://img.shields.io/badge/Snowflake-29B5E8?style=flat-square&logo=snowflake&logoColor=white" alt="Snowflake">
</p>
<!-- stack:end -->

---

### Shipped in public

The three newest public projects, picked and redrawn by this repository's own workflow.

<!-- projects:start -->
#### [LangChain Implementation](https://github.com/gabrantoniette/lang-chain-implementation): a chat endpoint that routes by intent

<p>
  <a href="https://github.com/gabrantoniette/lang-chain-implementation">
    <img src="https://img.shields.io/badge/Repository-lang--chain--implementation-1F3864?style=flat-square&logo=github&logoColor=white" alt="lang-chain-implementation repository">
  </a>
  <img src="https://img.shields.io/github/last-commit/gabrantoniette/lang-chain-implementation?style=flat-square&color=4A7DBF" alt="Date of the last commit">
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/languages/lang-chain-implementation-dark.svg">
    <img src="assets/generated/languages/lang-chain-implementation-light.svg" alt="Languages in lang-chain-implementation, by share of code">
  </picture>
</p>

A Fastify endpoint backed by a LangGraph.js state graph. A question comes in at `POST /chat`, a first node works out what the message is asking for, and a conditional edge sends it to the node that handles it: make it uppercase, make it lowercase, or answer that the command is unknown. Every branch ends in the same node, which turns the result into the reply.

The commands are deliberately trivial, because the point is the graph itself: typed state, conditional routing and one node per responsibility. The intent step is keyword matching today, not a model, and the README says so. The graph also opens in LangSmith Studio with Chat mode available, which is what pushed me to build the state on `MessagesZodState`.

<details>
<summary><b>Decisions worth the click</b></summary>

<br>

- **State built on `MessagesZodState`.** It exposes `langgraph_type: "messages"` in the schema, which is what makes LangSmith Studio offer Chat mode; `output` and `command` have defaults so a client only has to send messages.
- **Routing is a conditional edge, not an `if` inside a node.** The intent node only labels the message; the graph decides where it goes, so adding a command means adding a node and a branch.
- **Three end-to-end tests through Fastify's `inject()`.** Upper case, lower case and unknown command run in-process, with no open port and no network.

</details>

<p>
  <code>TypeScript</code> <code>Node.js</code> <code>Fastify</code> <code>LangGraph</code> <code>LangChain</code>
</p>

<br>

#### [LLMs APIs Integrations](https://github.com/gabrantoniette/LLMs-APIs-integrations): a gateway that picks the model so the client doesn't

<p>
  <a href="https://github.com/gabrantoniette/LLMs-APIs-integrations">
    <img src="https://img.shields.io/badge/Repository-LLMs--APIs--integrations-1F3864?style=flat-square&logo=github&logoColor=white" alt="LLMs-APIs-integrations repository">
  </a>
  <img src="https://img.shields.io/github/last-commit/gabrantoniette/LLMs-APIs-integrations?style=flat-square&color=4A7DBF" alt="Date of the last commit">
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/languages/LLMs-APIs-integrations-dark.svg">
    <img src="assets/generated/languages/LLMs-APIs-integrations-light.svg" alt="Languages in LLMs-APIs-integrations, by share of code">
  </picture>
</p>

A collection of reference implementations for putting an LLM behind an HTTP API. The first one is a small Fastify gateway: the client posts a question, and the gateway sends it to OpenRouter with an ordered list of candidate models. OpenRouter falls back through the list and picks the provider by price, latency or throughput, and the response says which model actually answered.

The routing policy lives in one config file, so changing the fallback order or the sort strategy never touches the service code. The gateway refuses to start without an API key, and the repository's `main` is protected behind a CI check.

<details>
<summary><b>Decisions worth the click</b></summary>

<br>

- **Model fallback and provider sorting are delegated to OpenRouter.** The gateway sends `models[]` plus `provider.sort`; it doesn't reimplement retries.
- **The response names the model that answered.** A client can always tell which fallback it got.
- **The tests hit the real OpenRouter API, so they are not run in CI.** They need a key and depend on live provider rankings; CI runs the type check, and the README says exactly that.

</details>

<p>
  <code>TypeScript</code> <code>Node.js</code> <code>Fastify</code> <code>OpenRouter</code>
</p>

<br>

#### [RAG Implementation](https://github.com/gabrantoniette/rag-implementation): a GraphRAG that checks its own answers

<p>
  <a href="https://github.com/gabrantoniette/rag-implementation">
    <img src="https://img.shields.io/badge/Repository-rag--implementation-1F3864?style=flat-square&logo=github&logoColor=white" alt="rag-implementation repository">
  </a>
  <img src="https://img.shields.io/github/last-commit/gabrantoniette/rag-implementation?style=flat-square&color=4A7DBF" alt="Date of the last commit">
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/languages/rag-implementation-dark.svg">
    <img src="assets/generated/languages/rag-implementation-light.svg" alt="Languages in rag-implementation, by share of code">
  </picture>
</p>

A reusable GraphRAG in TypeScript. It loads documents into Neo4j (a vector index, a fulltext index and an entity graph), retrieves with vector and fulltext search fused together and expanded through the graph, and makes a single call to a free OpenRouter model. Then the answer is checked locally: every citation has to exist in the retrieved context, and every sentence is compared by embedding similarity with the passages it cites.

I built it around one question, can I trust this answer? A question the corpus can't answer is refused before the model is even called, and the Sources section is built by code from validated citations, never written by the model. The README reports numbers from commands in the repository, including the ones that went badly.

<details>
<summary><b>Decisions worth the click</b></summary>

<br>

- **A refusal is a correct answer.** An evidence gate refuses when the best passage scores below a threshold, which saves quota and avoids invention.
- **Zero cost, enforced.** Only free OpenRouter models are allowed, and a non-free one is refused before any request is made.
- **The reranker was not promoted.** Its nDCG@6 was 0.483 against 0.574 for the pass-through baseline, so the repository ships the baseline and says so. Adding the graph raised recall@6 from 0.813 to 0.875.
- **The domain is data, not code.** Prompts, corpus and evaluation sets live in a domain folder, and a test fails if domain vocabulary leaks into `src/core`.
- **20+ input formats, each one tested.** PDF with OCR, DOCX, CSV, audio and video go through the same pipeline, and 19 of 19 format fixtures retrieve their gold passage.
- **An agent can operate it, and that is measured too.** A read-only Grafana MCP queries logs and dashboards, a Playwright MCP drives the chat page and checks console errors and API calls, and a harness of its own (`mcp:eval`) passed all three scenarios: Grafana, Playwright and security.

</details>

<p>
  <code>TypeScript</code> <code>Neo4j</code> <code>OpenRouter</code> <code>TensorFlow.js</code> <code>Grafana</code> <code>MCP</code>
</p>
<!-- projects:end -->

---

### GitHub at a glance

<!-- cards:start -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=gabrantoniette&theme=github_dark">
    <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=gabrantoniette&theme=default">
    <img height="165" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=gabrantoniette&theme=default" alt="GitHub stats summary for gabrantoniette">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/languages-by-repo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/generated/languages-by-repo-light.svg">
    <img height="165" src="assets/generated/languages-by-repo-light.svg" alt="The three most used languages across my public repositories, each repository weighted equally">
  </picture>
</p>
<!-- cards:end -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=gabrantoniette&hide_border=true&background=0D111700&border=30363D&stroke=30363D&ring=4A7DBF&fire=4A7DBF&currStreakLabel=4A7DBF&sideLabels=8B949E&dates=6E7681&currStreakNum=E6EDF3&sideNums=E6EDF3">
    <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com/?user=gabrantoniette&hide_border=true&background=FFFFFF00&border=D0D7DE&stroke=D0D7DE&ring=1F3864&fire=1F3864&currStreakLabel=1F3864&sideLabels=5A6674&dates=8B949E&currStreakNum=12233F&sideNums=12233F">
    <img src="https://streak-stats.demolab.com/?user=gabrantoniette&hide_border=true&background=FFFFFF00&border=D0D7DE&stroke=D0D7DE&ring=1F3864&fire=1F3864&currStreakLabel=1F3864&sideLabels=5A6674&dates=8B949E&currStreakNum=12233F&sideNums=12233F" alt="Contribution streak for gabrantoniette">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=gabrantoniette&theme=github_dark">
    <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=gabrantoniette&theme=default">
    <img width="100%" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=gabrantoniette&theme=default" alt="Profile summary for gabrantoniette: commits, stars and contributions">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/languages-by-commit-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/generated/languages-by-commit-light.svg">
    <img height="165" src="assets/generated/languages-by-commit-light.svg" alt="The three most used languages across my public repositories, weighted by my commits to each">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=gabrantoniette&theme=github_dark">
    <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=gabrantoniette&theme=default">
    <img height="165" src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=gabrantoniette&theme=default" alt="Time of day when most commits happen">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/output/pacman-contribution-graph-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/output/pacman-contribution-graph.svg">
    <img src="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/output/pacman-contribution-graph.svg" width="100%" alt="Pac-Man eating my contribution graph, redrawn every day">
  </picture>
</p>

<p align="center">
  <sub>Some of my work lives in private repositories, so these charts tell part of the story, not all of it.</sub>
</p>

---

### Let's talk

If you hire for applied AI, or you're building an LLM product and want a second pair of eyes on how you evaluate it, the inbox is open.

<p>
  <a href="https://www.linkedin.com/in/gabriel-antoniette/">
    <img src="https://img.shields.io/badge/Message%20on%20LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="Message Gabriel on LinkedIn">
  </a>
  <a href="mailto:gabrantoniette@gmail.com">
    <img src="https://img.shields.io/badge/Send%20an%20email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Send Gabriel an email">
  </a>
</p>

<sub>The animated figures on this page are drawn in code by <a href="scripts/draw-motion.py">scripts/draw-motion.py</a>, and the Pac-Man game by a daily workflow. The language charts and the project language bars are drawn by this repository from my public repositories. The other stats cards are served by third-party open source projects. To host your own, see <a href="docs/self-host-stats.md">docs/self-host-stats.md</a>.</sub>
