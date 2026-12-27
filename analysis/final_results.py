import pandas as pd

results = {
    "Question": [
        "Q1: Total delivered orders",
        "Q2: City-wise net GMV ranking",
        "Q3: Night order percentage",
        "Q4: Average GMV (Night)",
        "Q4: Average GMV (Day)",
        "Q5: Night on-time delivery",
        "Q5: Day on-time delivery",
        "Q6: Night contribution margin/order",
        "Q6: Day contribution margin/order",
        "Q7: Worst city by night contribution margin",
        "Q8: Night repeat rate",
        "Q9: Night refund rate",
        "Q9: Day refund rate",
        "Q10: Duplicate rows removed",
        "Q11: Raw UTC timestamp rows",
        "Q12: Free-delivery orders/user",
        "Q12: Control orders/user",
        "Q12: Experiment lift"
    ],
    "Answer": [
        316981,
        "Bengaluru > Mumbai > Gurugram > Hyderabad",
        "16.89%",
        "₹475.08",
        "₹575.30",
        "80.31%",
        "66.58%",
        "-₹22.78",
        "₹97.17",
        "Hyderabad (-₹53.96/order)",
        "85.72%",
        "2.72%",
        "1.81%",
        3702,
        102224,
        0.7467,
        0.6501,
        "14.85%"
    ]
}

df = pd.DataFrame(results)

df.to_csv("data/final_results.csv", index=False)

print("FINAL PROJECT RESULTS")
print("---------------------")
print(df.to_string(index=False))
print("\nResults saved successfully to data/final_results.csv")