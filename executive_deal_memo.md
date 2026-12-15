# MEMORANDUM: Q1 H100 Cluster Vendor Selection & TCO Analysis

**TO:** VP of Infrastructure & Finance Leadership  
**FROM:** Compute Operations & Economics  
**SUBJECT:** 100x NVIDIA H100 Cluster Procurement Recommendation (AWS vs. CoreWeave vs. Regional Cloud)  

---

### 1. Executive Recommendation
We recommend awarding our **100-GPU NVIDIA H100 (720 hrs/month)** production workload contract to **CoreWeave** at **$3.20/GPU-hr**. 

While a Small Regional Cloud offers a lower headline rate ($2.40/hr), reliability losses (72% goodput) and onboarding overhead ($25,000) inflate its actual cost per productive compute hour above CoreWeave. Selecting CoreWeave delivers **$268,600/month ($3.22M annualized)** in direct TCO savings compared to AWS while preserving reliable training throughput.

---

### 2. Unit Economics Comparison (100x H100s @ 720 Hours/Month)

* **AWS (Hyperscaler):** $504,000/mo True TCO | 98% Goodput | **$9.52/productive hr** (at 75% utilization). Highest reliability, but prohibitively expensive for sustained training runs.
* **CoreWeave (Neocloud — RECOMMENDED):** $235,400/mo True TCO ($230.4k compute + $5k setup) | 88% Goodput | **$4.95/productive hr** (at 75% utilization). Best balance of cluster stability and unit cost.
* **Small Regional Cloud:** $197,800/mo True TCO ($172.8k compute + $25k setup) | 72% Goodput | **$5.09/productive hr** (at 75% utilization). Frequent node interruptions waste 14,040 fewer productive hours than AWS and 8,640 fewer than CoreWeave.

---

### 3. Downside Stress-Test (40% Utilization Scenario)
If workload utilization drops from 75% to **40%** due to data-pipeline bottlenecks or model evaluation pauses:
* **CoreWeave** remains the cost leader at **$9.29/productive hr** ($154,299 in idle/crash waste).
* **Regional Cloud** degrades to **$9.54/productive hr** because fixed setup overhead ($25k) and low goodput (72%) compound under low utilization.
* **AWS** spikes to **$17.86/productive hr** ($306,432 in wasted spend).

---

### 4. Next Steps & Contract Guardrails
1. **SLA Clause:** Negotiate a minimum **88% goodput / uptime SLA** with CoreWeave, with service credits triggered if node failure rates exceed 12%.
2. **Utilization Telemetry:** Deploy automated cluster idle-monitoring alerts to maintain >75% utilization and prevent idle burn.
