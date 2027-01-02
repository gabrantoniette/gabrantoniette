<p><picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="assets/headings/header-dark.svg"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/headings/header-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/headings/header-narrow-light.svg"><img src="assets/headings/header-light.svg" alt="From Brazil. Gabriel Antoniette, Data &amp; AI Engineer"></picture></p>

<p><a href="https://www.linkedin.com/in/gabriel-antoniette/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/linkedin-dark.svg"><img src="assets/headings/linkedin-light.svg" alt="LinkedIn"></picture></a>&nbsp; <a href="mailto:gabrantoniette@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/email-dark.svg"><img src="assets/headings/email-light.svg" alt="Email"></picture></a></p>

Open to **Data Engineering** and **AI Engineering** roles

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/about-dark.svg"><img src="assets/headings/about-light.svg" alt="About"></picture></h2>

I'm a data engineer moving deeper into AI engineering. I like systems where the model understands and the code decides.

<picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="assets/drawings/facts-dark.svg"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/drawings/facts-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/drawings/facts-narrow-light.svg"><img src="assets/drawings/facts-light.svg" alt="4+ years in cloud pipelines, data transformation and data quality. 50+ Azure Data Factory pipelines supported in an Intel supply chain project. 10+ reports built for end users: executives, business teams, the People team and my own team. SAP to Azure: I helped migrate a system from HANA to Azure, building and validating metrics across the layers, and monitoring pipelines and master data."></picture>

<h2><picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="assets/headings/selected-work-dark.svg"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/headings/selected-work-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/headings/selected-work-narrow-light.svg"><img src="assets/headings/selected-work-light.svg" alt="Selected work, the coolest part of all"></picture></h2>

### ExpenseBot `private`

A chat bot that records, queries and undoes expenses in my Excel spreadsheets.

<sub>TypeScript · LangGraph · OpenRouter · PostgreSQL · zod</sub>

<picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="assets/drawings/expensebot-dark.svg"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/drawings/expensebot-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/drawings/expensebot-narrow-light.svg"><img src="assets/drawings/expensebot-light.svg" alt="I write “Lunch, 32 reais, today”. The model understands item, amount and date. The code writes the row."></picture>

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

Ranks models by price, latency or throughput and falls back on failure.

<sub>TypeScript · Fastify · OpenRouter</sub>

<picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="assets/drawings/gateway-dark.svg"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/drawings/gateway-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/drawings/gateway-narrow-light.svg"><img src="assets/drawings/gateway-light.svg" alt="The client asks one question. The gateway ranks the models: the first fails, the second answers. The client gets the answer, and which model gave it."></picture>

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

A medallion pipeline that feeds clean data to a neural network.

<sub>Python · pandas · JavaScript · TensorFlow.js · Node.js</sub>

<picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="assets/drawings/students-dark.svg"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/drawings/students-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/drawings/students-narrow-light.svg"><img src="assets/drawings/students-light.svg" alt="Bronze: 10,000 messy rows, as they arrived. Silver: 6,574 valid under the data contract. Gold: vectors that train a TensorFlow.js network."></picture>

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

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/toolbox-dark.svg"><img src="assets/headings/toolbox-light.svg" alt="Toolbox"></picture></h2>

<table>
  <tr><th align="left" width="50%">Data engineering</th><th align="left" width="50%">AI engineering</th></tr>
  <tr valign="top">
    <td><sub>Pipelines</sub><br><b>Azure Data Factory</b>, <b>Databricks</b>, <b>PySpark</b>, AutoSys</td>
    <td><sub>Systems</sub><br><b>LangGraph</b>, LangChain, RAG, GraphRAG, Agents, MCP</td>
  </tr>
  <tr valign="top">
    <td><sub>Data platforms</sub><br><b>SAP HANA</b>, Snowflake, Denodo, Power BI</td>
    <td><sub>Models</sub><br><b>OpenRouter</b>, Anthropic API, Gemini API, Prompt engineering, LLM evaluation</td>
  </tr>
  <tr><td colspan="2"><sub>Both</sub><br><b>Python</b>, <b>SQL</b>, <b>TypeScript</b>, <b>JavaScript</b>, <b>PostgreSQL</b>, <b>Fastify</b>, FastAPI, Neo4j, Docker, GitHub Actions, Azure DevOps</td></tr>
</table>

<sub>In bold: used in the work on this page.</sub>

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/headings/contributions-dark.svg"><img src="assets/headings/contributions-light.svg" alt="Contributions"></picture></h2>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/output/snake-dark.svg"><img src="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/output/snake-light.svg" alt="A snake eating my contribution graph, redrawn every day" width="100%"></picture>

<picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="assets/generated/stats-dark.svg"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/generated/stats-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/generated/stats-narrow-light.svg"><img src="assets/generated/stats-light.svg" alt="My public repositories, commits and pull requests, and my top 3 languages, recounted every day"></picture>

```python
gabriel = {
    "role": "Data & AI Engineer",
    "open_to": ["Data", "AI"],
    "degree": "Data Science, FIAP",
    "studying": "Applied AI, UNIPDS",
    "speaks": ["pt-BR", "en"],
    "based_in": "Brazil",
}
```

<p><picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="assets/headings/closing-dark.svg"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/headings/closing-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/headings/closing-narrow-light.svg"><img src="assets/headings/closing-light.svg" alt="Need someone for your data or AI team?"></picture></p>

[Message me on LinkedIn](https://www.linkedin.com/in/gabriel-antoniette/) or [send an email](mailto:gabrantoniette@gmail.com).
