"""
GPU Vendor TCO & Goodput Simulator
Evaluates AWS, CoreWeave, and Regional Cloud on True Cost per Productive GPU-Hour
across Normal (75% utilization) and Worst-Case (40% utilization) scenarios.
"""

import pandas as pd


def simulate_vendor_tco(
    num_gpus: int = 100,
    hours_per_month: int = 720,
    scenario: str = "Normal",
) -> pd.DataFrame:
    utilization = 0.75 if scenario.lower() == "normal" else 0.40

    vendors = [
        {"Vendor": "AWS (Hyperscaler)", "Sticker_Price_Hr": 7.00, "Goodput": 0.98, "Setup_Failure_Cost": 0},
        {"Vendor": "CoreWeave (Neocloud)", "Sticker_Price_Hr": 3.20, "Goodput": 0.88, "Setup_Failure_Cost": 5000},
        {"Vendor": "Regional Cloud", "Sticker_Price_Hr": 2.40, "Goodput": 0.72, "Setup_Failure_Cost": 25000},
    ]

    df = pd.DataFrame(vendors)
    df["Monthly_Sticker_Bill"] = df["Sticker_Price_Hr"] * num_gpus * hours_per_month
    df["Effective_Price_Hr"] = (df["Sticker_Price_Hr"] / df["Goodput"]).round(2)
    df["True_TCO"] = df["Monthly_Sticker_Bill"] + df["Setup_Failure_Cost"]
    df["Utilization"] = utilization
    df["Productive_GPU_Hours"] = (num_gpus * hours_per_month * df["Goodput"] * utilization).round(0)
    df["True_Cost_Per_Productive_Hr"] = (df["True_TCO"] / df["Productive_GPU_Hours"]).round(2)
    df["Wasted_Spend"] = (df["True_TCO"] - (df["Productive_GPU_Hours"] * df["Sticker_Price_Hr"])).round(2)

    min_true_cost = df["True_Cost_Per_Productive_Hr"].min()
    df["Verdict"] = df["True_Cost_Per_Productive_Hr"].apply(
        lambda x: "WINNER - BEST VALUE" if x == min_true_cost else "EXPENSIVE"
    )

    aws_tco = df.loc[df["Vendor"] == "AWS (Hyperscaler)", "True_TCO"].values[0]
    df["Monthly_Savings_vs_AWS"] = aws_tco - df["True_TCO"]

    return df


if __name__ == "__main__":
    for scen in ["Normal", "Worst"]:
        print(f"\n=== SCENARIO: {scen.upper()} ===")
        result = simulate_vendor_tco(scenario=scen)
        print(
            result[
                [
                    "Vendor",
                    "Sticker_Price_Hr",
                    "Goodput",
                    "True_TCO",
                    "Productive_GPU_Hours",
                    "True_Cost_Per_Productive_Hr",
                    "Verdict",
                ]
            ].to_string(index=False)
        )
