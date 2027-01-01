<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/kicker-dark.svg"><img src="assets/headings/kicker-light.svg" alt="From Brazil"></picture><br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/name-dark.svg"><img src="assets/headings/name-light.svg" alt="Gabriel Antoniette"></picture><br>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/role-dark.svg"><img src="assets/headings/role-light.svg" alt="Data &amp; AI Engineer"></picture>
</p>

<p align="center">
  <picture><img src="assets/headings/dot.svg" alt=""></picture>&nbsp; Open to <b>Data Engineering</b> and <b>AI&nbsp;Engineering</b> roles<br>
  <a href="https://www.linkedin.com/in/gabriel-antoniette/">LinkedIn</a> &nbsp;·&nbsp; <a href="mailto:gabrantoniette@gmail.com">Email</a>
</p>

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/about-dark.svg"><img src="assets/headings/about-light.svg" alt="About"></picture><rp>About</rp></h2>

I'm a data engineer with 4+ years of experience in cloud pipelines, data transformation and data quality. My most relevant chapter was an Intel project for Demand Planning and Supply Chain, where I supported more than 50 Azure Data Factory pipelines, built SQL and PySpark metrics on a Databricks medallion architecture and helped validate the migration from SAP HANA to Azure. Today I'm specializing in AI engineering, and the project that best shows it is ExpenseBot, a chat bot where the model understands what I write and the code decides what gets written to my spreadsheets.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Gabriel:
    role: str = "Data & AI Engineer"
    experience: str = "4+ years in cloud pipelines and data quality"
    open_to: tuple = ("Data Engineering", "AI Engineering")
    education: tuple = (
        "Technologist Degree in Data Science, FIAP",
        "Postgrad in Software Engineering with Applied AI, UNIPDS (in progress)",
    )
    languages: tuple = ("Portuguese (native)", "English (professional)")
    based_in: str = "Brazil"
```

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/selected-work-dark.svg"><img src="assets/headings/selected-work-light.svg" alt="Selected work"></picture><rp>Selected work</rp></h2>

### ExpenseBot <kbd>private</kbd>

*the LLM understands, code decides and writes*<br>
A chat bot that records, queries and undoes expenses in my Excel spreadsheets. The model only turns the sentence into structured data; the code is what writes to the spreadsheet and calculates the numbers.<br>
<sub>TypeScript · LangGraph · OpenRouter · PostgreSQL · zod</sub>

<details>
<summary>How it works, and why</summary>

<br>

- **LangGraph flow:** guardrails, understanding, resolution and writing as separate nodes, with the model's output validated by zod.
- **Two-layer guardrails:** code rules against prompt injection, including disguised attacks, then an LLM judge.
- **Safe writes:** edits only what it needs, checks the result cell by cell and backs up the file first.
- **Privacy and access:** the model never sees spreadsheet rows; password, idle lock and a cap on how much data is shown.
- **Asks, never guesses:** missing details become questions, with undo and a review mode for gaps and duplicates.
- **Analytics:** a PostgreSQL copy of the spreadsheets, queried only with SQL fixed in code.

</details>

### [LLMs APIs Integrations](https://github.com/gabrantoniette/LLMs-APIs-integrations)

*a gateway that picks the model*<br>
Ranks models by price, latency or throughput and falls back on failure.<br>
<sub>TypeScript · Fastify · OpenRouter</sub>

<details>
<summary>How it works, and why</summary>

<br>

A collection of reference implementations for putting an LLM behind an HTTP API. The first one is a small Fastify gateway: the client posts a question, and the gateway sends it to OpenRouter with an ordered list of candidate models. OpenRouter falls back through the list and picks the provider by price, latency or throughput, and the response says which model actually answered.

The routing policy lives in one config file, so changing the fallback order or the sort strategy never touches the service code. The gateway refuses to start without an API key, and the repository's `main` is protected behind a CI check.

- **Model fallback and provider sorting are delegated to OpenRouter.** The gateway sends `models[]` plus `provider.sort`; it doesn't reimplement retries.
- **The response names the model that answered.** A client can always tell which fallback it got.
- **The tests hit the real OpenRouter API, so they are not run in CI.** They need a key and depend on live provider rankings; CI runs the type check, and the README says exactly that.

</details>

### [Students Categorization](https://github.com/gabrantoniette/students-categorization)

*from a dirty CSV to a neural network*<br>
A medallion pipeline in Python validates 10,000 messy rows against a data contract and feeds the valid ones to a TensorFlow.js network in Node.<br>
<sub>Python · pandas · JavaScript · TensorFlow.js · Node.js</sub>

<details>
<summary>How it works, and why</summary>

<br>

A study project that walks the whole path of a classification problem. A Python medallion pipeline takes 10,000 rows of messy, fictional student data, validates them against a JSON data contract and encodes the 6,574 valid students as vectors for a TensorFlow.js network running in Node.

The whole path is done: bronze keeps the CSV as it arrived, silver applies the contract and records why each of the 3,248 rejected rows failed, gold writes the input and output vectors, and a TensorFlow.js network trains on them. Students who sign up later take the same path in files of their own, and the network suggests a category for each of them. What it still doesn't do is test the model on students it has never seen, and the README says so.

- **A contract decides what valid means.** Types, ranges, allowed values and synonyms live in one JSON file, so `sp`, `São Paulo, SP` and `sao paulo - sp` all land on `São Paulo` without an `if` in the cleaning code.
- **Rejected rows keep their reason.** Silver never drops a bad row silently: it keeps the raw values, the source line and one error column per field, so every rejection traces back to a line of the CSV.
- **Age is scaled by the contract, not by the data.** Min-max uses the contract's 18 to 65 bounds instead of the dataset's own minimum and maximum, so a new student at prediction time lands on the same scale as the training set.
- **The sign-up time is the watermark.** A run reads the whole file of new students but adds only the ones who signed up after the last student already in, so running it twice adds nothing. Every line that stays out goes to a quarantine file once, with its reason: invalid, empty, duplicate or late.
- **The roadmap is public and honest.** Contract, the three layers, training, new students and their categories are checked off; evaluating the model on unseen students is not, and the README lists it as a known issue. A study project that claims to be finished teaches nobody anything.

</details>

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/toolbox-dark.svg"><img src="assets/headings/toolbox-light.svg" alt="Toolbox"></picture><rp>Toolbox</rp></h2>

**Languages**<br>
Python · SQL · TypeScript · JavaScript

**Data engineering**<br>
Azure Data Factory · Databricks · PySpark · SAP HANA · Snowflake · Denodo · AutoSys

**AI engineering**<br>
RAG · GraphRAG · Agents · Prompt engineering · LLM evaluation<br>
LangGraph · LangChain · MCP · Anthropic API · Gemini API · OpenRouter

**Backend**<br>
FastAPI · Fastify · PostgreSQL · Neo4j

**Infra and BI**<br>
Docker · GitHub Actions · Azure DevOps · Power BI

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/contributions-dark.svg"><img src="assets/headings/contributions-light.svg" alt="Contributions"></picture><rp>Contributions</rp></h2>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/output/snake-dark.svg"><img src="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/output/snake-light.svg" alt="A snake eating my contribution graph, redrawn every day" width="100%"></picture>
