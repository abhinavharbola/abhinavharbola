<div align="center">

<a id="terminal"></a>

<a href="https://www.abhinavharbola.me">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/terminal/identity-mobile.png">
    <source media="(max-width: 600px)" srcset="assets/terminal/identity-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/terminal/identity.png">
    <img src="assets/terminal/identity.gif" width="100%" alt="Abhinav Harbola, AI/ML Engineer and Data Scientist based in Varanasi, India. Open my portfolio.">
  </picture>
</a>

**Open to AI/ML engineering and data science roles** · Remote or relocation

[FEATURED](#featured) &nbsp; / &nbsp; [ABOUT](#about) &nbsp; / &nbsp; [TOOLKIT](#toolkit) &nbsp; / &nbsp; [EVALUATION](#evaluation) &nbsp; / &nbsp; [CONNECT](#connect)

</div>

---

<a id="featured"></a>

<div align="center">

<a href="https://github.com/abhinavharbola/reelbench">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/terminal/reelbench-mobile.png">
    <source media="(max-width: 600px)" srcset="assets/terminal/reelbench-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/terminal/reelbench.png">
    <img src="assets/terminal/reelbench.gif" width="100%" alt="ReelBench on MovieLens 25M. Recall@10 was 0.0243 for popularity, 0.0336 for item-item CF, 0.0376 for ALS, 0.0329 for Two-Tower with a ranker, and 0.0485 for SASRec with a ranker.">
  </picture>
</a>

**[ReelBench](https://github.com/abhinavharbola/reelbench) · Can a recommender beat a list of popular movies?**

On MovieLens 25M, SASRec with a LightGBM ranker **doubled Recall@10** over the popularity baseline. All five approaches still covered less than 6% of the catalog.

</div>

<details>
<summary><strong>OPEN / How I kept future ratings out of training</strong></summary>

I built the evaluation harness before training any models. A separate cutoff for each user can let one person's future ratings influence another person's recommendations. I used one global cutoff and wrote a test that catches a leak a per-user check misses.

The ranker learns from a second time split inside the training data. I only use the final test set to compare the five approaches.

</details>

<a id="about"></a>

### 01 / About me

I'm **Abhinav Harbola**. I build LLM agents, retrieval systems and machine learning pipelines in Python. I'm especially interested in deciding **when a system can act on its own**.

In [IssueOps MCP](https://github.com/abhinavharbola/issueops-mcp), an agent can suggest closing a GitHub issue, but a person has to approve the change. Only the review dashboard holds the write token.

In [Credit Risk Autopilot](https://github.com/abhinavharbola/credit-risk-autopilot), I let the simulated pipeline replace a model automatically. A challenger has to beat the current model on held-out data and pass a bootstrap significance test.

I studied Computer Science and Engineering at **Lovely Professional University** (B.Tech, 2026) and interned in data science at **Coding Blocks**.

<a id="toolkit"></a>

### 02 / My toolkit

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/terminal/toolkit-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/terminal/toolkit-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/terminal/toolkit.png">
  <img src="assets/terminal/toolkit.gif" width="100%" alt="My toolkit spans LLM agents, machine learning, statistical inference and MLOps.">
</picture>

| Project | Tools I used |
| :--- | :--- |
| [Kubernetes Gated RAG](https://github.com/abhinavharbola/kubernetes-gated-rag) | LangGraph, Qdrant, FlashRank, Ragas |
| [ReelBench](https://github.com/abhinavharbola/reelbench) | PyTorch, FAISS, LightGBM, FastAPI |
| [DemandLens](https://github.com/abhinavharbola/demand-lens) | XGBoost, Prophet, statsmodels, Streamlit |
| [Causal Inference Lab](https://github.com/abhinavharbola/causal-inference-lab) | Python, SQL, scikit-learn, SQLite |
| [Credit Risk Autopilot](https://github.com/abhinavharbola/credit-risk-autopilot) | MLflow, DVC, PostgreSQL, GitHub Actions |

<details>
<summary><strong>OPEN / Checks I built into these projects</strong></summary>

- **Retrieval.** [Kubernetes Gated RAG](https://github.com/abhinavharbola/kubernetes-gated-rag) checks the relevance of retrieved documentation before generating an answer. If the evidence falls below the threshold, it stops.
- **Forecasting.** [DemandLens](https://github.com/abhinavharbola/demand-lens) checks every number in the LLM's report against the underlying forecast data.
- **Causal inference.** In [Causal Inference Lab](https://github.com/abhinavharbola/causal-inference-lab), one audience segment looked promising, but its confidence interval included zero. I left the result inconclusive.

</details>

<a id="evaluation"></a>

### 03 / How I evaluate my work

<a href="https://github.com/abhinavharbola/shipping-policy-ab-testing">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/terminal/evaluation-mobile.png">
    <source media="(max-width: 600px)" srcset="assets/terminal/evaluation-mobile.gif">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/terminal/evaluation.png">
    <img src="assets/terminal/evaluation.gif" width="100%" alt="Simulated free-shipping A/B test. The estimated increase in complaints was 1.73 percentage points. Its 95% confidence interval, 1.18 to 2.27 points, crossed the 2.0-point limit.">
  </picture>
</a>

**Would I roll out free shipping?** My answer was **no**. In my [preregistered, simulated A/B test](https://github.com/abhinavharbola/shipping-policy-ab-testing), average order value rose by BRL 38.07. The estimated increase in complaints was 1.73 percentage points, but the confidence interval crossed my preset limit of 2.0 points.

<details>
<summary><strong>OPEN / Did adding a critic improve the research agent?</strong></summary>

In a paired ablation on five hand-picked companies, I ran my [Competitive Intelligence Agent](https://github.com/abhinavharbola/competitive-intelligence-agent) with and without a critic that sends the agent back to fill gaps in its research.

| Average per brief | Without critic | With critic |
| :--- | ---: | ---: |
| Completeness, scored by one LLM judge | 3.8 / 5 | 4.8 / 5 |
| Tool calls | 6.2 | 10.8 |
| Elapsed time | About 40 s | About 96 s |

The critic improved completeness on this small sample. It also more than doubled the wait.

</details>

<details>
<summary><strong>OPEN / Which customers should get a retention offer?</strong></summary>

In [Profit-Aware Churn Prediction](https://github.com/abhinavharbola/profit-aware-churn-prediction), I compared a fixed 0.5 churn threshold with a policy that weighs each customer's expected return against the offer cost. The second policy produced **2.4x the simulated profit** in one test window. That estimate assumes a fixed offer success rate.

</details>

<a id="connect"></a>

### 04 / Connect

<div align="center">

<a href="https://www.abhinavharbola.me"><img src="assets/terminal/portfolio.png" height="34" alt="Portfolio"></a>
<a href="https://www.linkedin.com/in/abhinavharbola"><img src="assets/terminal/linkedin.png" height="34" alt="LinkedIn"></a>
<a href="mailto:abhinavdaharbola@gmail.com"><img src="assets/terminal/email.png" height="34" alt="Email"></a>
<a href="https://github.com/abhinavharbola/abhinavharbola/releases/latest/download/abhinav_harbola_ai_ml.pdf"><img src="assets/terminal/resume.png" height="34" alt="Resume"></a>

[All repositories](https://github.com/abhinavharbola?tab=repositories) &nbsp; / &nbsp; [Animation source](scripts/render_terminal.py) &nbsp; / &nbsp; [Back to top](#terminal)

</div>
