# Sales Pipeline Win-Loss Analytics

**Transforming raw CRM pipeline data into actionable, diagnostic sales strategies to minimize revenue leakage and maximize win rates.**

---

## Executive Summary & Business Background

Sales pipelines leak revenue at various stages, yet many organizations operate in the dark regarding *why* specific deals fall through. Without a data-driven understanding of the underlying causes, sales teams rely on intuition rather than empirical evidence to prioritize leads, allocate resources, and coach agents.

This project is designed specifically for **Sales Managers** and revenue leaders. It moves beyond standard descriptive reporting to provide a clear, diagnostic tool that uncovers the hidden mechanics of the sales cycle.

The primary objective is to identify which specific variables — assigned sales agent, target sector, regional office, product, deal size, or sales cycle length — carry the highest weight in determining whether a deal closes as a **Win** or a **Loss**. The analysis covers **6,711 closed deals** (4,238 Won, 2,473 Lost) drawn from a fictional company's CRM, spanning roughly 14 months of activity, and benchmarks every factor against the **63.2% overall win rate baseline**.

---

## Dataset

The analysis uses the [CRM Sales Opportunities](https://www.kaggle.com/datasets/innocentmfa/crm-sales-opportunities) dataset from Kaggle, downloaded automatically via `kagglehub` in the setup notebook. It consists of four relational tables that are merged into a single analysis-ready frame:

| Table | Description |
|---|---|
| `sales_pipeline.csv` | One row per opportunity: agent, product, account, deal stage, engage/close dates, close value |
| `accounts.csv` | Client firmographics: sector, revenue, employees, location, parent company |
| `sales_teams.csv` | Sales agent → manager → regional office mapping |
| `products.csv` | Product name, series, and suggested sales price |
| `data_dictionary.csv` | Field-level documentation for the tables above |

> **Note:** Downloading the dataset requires Kaggle API credentials (`kaggle.json`) configured for `kagglehub`. See the [Kaggle API docs](https://github.com/Kaggle/kagglehub).

---

## Repository Structure

```text
CRM/
├── config.py                  # Centralized path config (DATA_DIR, NOTEBOOKS_DIR, OUTPUTS_DIR)
├── requirements.txt           # Python dependencies
├── data/
│   ├── raw/                   # Source CSVs (downloaded by 01. Setup)
│   └── processed/             # sales_pipeline_cleaned.csv (output of 02. Cleaning)
├── notebooks/
│   ├── 01. Setup.ipynb                # Download & install the dataset
│   ├── 02. Cleaning.ipynb             # Merge tables, clean, engineer features
│   ├── 03. Win-Loss Analysis.ipynb    # EDA, factor analysis, recommendations
│   
├── Output/                    # Generated EDA charts (.png)
└── readme.md
```

---

## Getting Started

### 1. Create a virtual environment

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Execution Workflow

Launch Jupyter Lab / Notebook and run the files in `notebooks/` **in order** — each step depends on the artifacts produced by the previous one:

1. **`01. Setup.ipynb`** — Downloads the Kaggle dataset (via `kagglehub`) into `data/raw/`. Skips the download if the data is already present.
2. **`02. Cleaning.ipynb`** — Filters to closed deals (Won/Lost), merges the four tables, fixes data-quality issues (e.g. `GTXPro` → `GTX Pro`, `technolgy` → `technology`), and engineers features: `outcome` (1 = Won, 0 = Lost), `sales_cycle_days`, and `is_subsidiary`. Writes `data/processed/sales_pipeline_cleaned.csv`.
3. **`03. Win-Loss Analysis.ipynb`** — Full EDA, single-factor and interaction analysis against the 63.2% baseline, and a prioritized set of manager recommendations. Saves charts to `Output/`.
4. **`04. Classification Model.ipynb`** — *Work in progress.* Will build a predictive Win/Loss classifier (logistic regression) on the engineered features.

---

## Key Business Insights

Every factor is measured as a win rate and compared against the **63.2% baseline**.

| Factor | Best → Worst Spread | Key Takeaway |
|---|---|---|
| **Sales Cycle Tier** | 16.8 pp | Deals closing in **< 8 days win only 53.5%** — quick closes are quick rejections. 26.6% of all losses close in under 8 days. |
| **Agent Performance** | 15.4 pp | Top agents (70.4%) beat bottom agents (55.0%) by ~15 pp — the **largest human-level lever**. |
| Product | 4.5 pp | MG Special leads (64.8%); MG Advanced trails (60.3%) — modest but real. |
| Sector | 3.6 pp | Marketing leads, Finance trails — too small to restructure around. |
| Deal Size Tier | 3.6 pp | Mid-large deals ($1.1k–$4.8k) underperform unexpectedly. |
| Manager | 2.3 pp | Manager aggregates mask much wider agent-level variance underneath. |
| Region | 1.3 pp | Effectively no regional effect. |
| Series | 0.7 pp | GTX vs MG distinction is negligible. |
| Subsidiary Status | 0.5 pp | No meaningful effect — a null finding. |

**Top product × sector combinations** (≥ 30 deals) close 8–10 pp above baseline: MG Special × Telecommunications (72.9%), GTX Pro × Services (71.9%), MG Advanced × Entertainment (71.2%).

### Three actions for sales managers

1. **Investigate fast-closing lost deals.** 26.6% of all losses close in under 8 days — these are missed engagement opportunities, not efficient losses.
2. **Prioritize agent-level coaching over territory optimization.** The 15.4 pp top-to-bottom agent gap dwarfs every product, sector, or region effect.
3. **Direct effort toward proven product × sector combinations.** Pair the right product with the right sector and build it into outreach targeting.

---

## Tech Stack

- **Python** — pandas, NumPy
- **Visualization** — matplotlib, seaborn
- **Modeling** — scikit-learn (logistic regression)
- **Data access** — kagglehub
- **Environment** — Jupyter Notebook

---

## Author & Contact

**Muhammad Raffi Fahrezi**
*Data Scientist / Analyst*

- **LinkedIn:** [linkedin.com/in/raffiifahrezii](https://www.linkedin.com/in/raffiifahrezii/)
- **GitHub:** [@VVeebu](https://github.com/VVeebu)
- **Email:** [mrafifahrezi21@gmail.com](mailto:mrafifahrezi21@gmail.com)
