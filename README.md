# GPU Compute Vendor TCO & Goodput Simulator

A dynamic unit-economics model comparing **AWS (Hyperscaler)**, **CoreWeave (Neocloud)**, and **Regional Cloud** providers for a **100x NVIDIA H100** cluster (720 hours/month). Instead of evaluating vendors on raw sticker price, this model captures **cluster goodput (reliability)**, **engineering setup failure overhead**, and **actual GPU utilization** to compute the **True Cost per Productive GPU-Hour**.

---

## 📊 Key Results: Sticker Price vs. True Productive Cost

| Metric | AWS (Hyperscaler) | CoreWeave (Neocloud) | Regional Cloud |
| :--- | :---: | :---: | :---: |
| **GPU Type & Cluster Size** | 100x NVIDIA H100 | 100x NVIDIA H100 | 100x NVIDIA H100 |
| **Sticker Price ($/GPU-hr)** | $7.00 | $3.20 | $2.40 |
| **Monthly Sticker Bill** | $504,000 | $230,400 | $172,800 |
| **Cluster Goodput / Reliability (%)** | 98.0% | 88.0% | 72.0% |
| **Effective $/GPU-hr (Reliability-Adjusted)** | $7.14 | $3.64 | $3.33 |
| **Setup / Engineering Failure Cost** | $0 | $5,000 | $25,000 |
| **True Monthly TCO** | **$504,000** | **$235,400** | **$197,800** |
| **Normal Scenario (75% Util) — Productive Hrs** | 52,920 hrs | 47,520 hrs | 38,880 hrs |
| **Normal Scenario — True Cost / Productive Hr** | $9.52 | **$4.95 (WINNER)** | $5.09 |
| **Worst Scenario (40% Util) — Productive Hrs** | 28,224 hrs | 25,344 hrs | 20,736 hrs |
| **Worst Scenario — True Cost / Productive Hr** | $17.86 | **$9.29 (WINNER)** | $9.54 |
| **Monthly Savings vs. AWS** | $0 | **$268,600** | $306,200 |

> **Core Analytical Takeaway:** Regional Cloud looks 25% cheaper than CoreWeave on sticker price ($2.40 vs. $3.20/hr), but its 72% goodput and $25k setup friction destroy 28% of compute capacity—making **CoreWeave** the optimal vendor across both normal (75% utilization) and stress-test (40% utilization) regimes.

---

## ⚙️ Model Architecture & Excel Formulas

* **True TCO:** `Monthly Sticker Bill + Setup / Engineering Failure Cost`
* **Productive GPU Hours:** `Num_GPUs × Hours_Per_Month × Goodput_% × Actual_Utilization_%`
* **True Cost per Productive Hour:** `True TCO / Productive GPU Hours`
* **Wasted Spend (Idle + Crashes):** `True TCO - (Productive GPU Hours × Sticker Price)`
* **Dynamic Scenario Switch:** `=IF(Condition="Normal", 0.75, 0.40)` toggles cluster utilization across all vendor columns simultaneously.
* **Automated Vendor Selection:** `=IF(True_Cost_Hr = MIN($C$14:$E$14), "WINNER - BEST VALUE", "EXPENSIVE")`
* **Vendor Lookup Tool:** `XLOOKUP` selector dynamically retrieves vendor pricing and unit-cost benchmarks.

---

## 📂 Repository Structure

* `GPU_Vendor_TCO_Model.xlsx` — Interactive multi-tab spreadsheet model (Vendor TCO Engine, Raw Usage Logs, Pivot Summary)
* `executive_deal_memo.md` — 1-page GTM & Infrastructure procurement recommendation memo
* `tco_simulator.py` — Python replication of the TCO and scenario sensitivity engine
* `gpu_spend_analysis.sql` — SQL queries aggregating multi-vendor H100/H200 usage and effective hourly rates
* `screenshots/` — Visual snapshots of Normal (75%) and Worst (40%) scenario outputs
