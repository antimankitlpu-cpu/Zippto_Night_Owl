# Zippto Night Owl dataset (v1.1)

India AI Open, Round 2, Data Analyst (Build).

- `orders.csv`: about 340,000 raw order rows over 16 weeks (from 3 August 2026), with promo codes, delivery fees, promised and delivered minutes, refunds (negative rows, status REFUNDED) and real-world mess: duplicates, city spellings, UTC and IST timestamps mixed (`source_system`), test orders.
- `customers.csv`, `stores.csv`, `riders.csv`: dimensions.
- `experiment_assignment.csv`: each customer's group (`free_delivery` or `control`) for the night free-delivery experiment.
- `cost_sheet.json`, `cost_rider_by_hour.csv`: margin, packaging, night store and rider costs.
- `questions.md`: the 12 business questions and the definitions to use.

v1.1 adds `questions.md` and this README. The data files are unchanged from v1.

## Project Overview

**Project Name:** Zippto Night Owl

**Objective:** Analyze whether late-night food delivery orders (12 AM to 4 AM) are profitable or loss-making.

## Tools and Technologies
- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- VS Code

## Key Business Findings

| Metric | Result |
|---|---:|
| Delivered Orders | 316,981 |
| Night Order Share | 16.89% |
| Night Average GMV | ₹475.08 |
| Day Average GMV | ₹575.30 |
| Night Contribution / Order | -₹22.78 |
| Day Contribution / Order | ₹97.17 |
| Night Repeat Rate | 85.72% |
| Night Refund Rate | 2.72% |
| Day Refund Rate | 1.81% |
| Experiment Lift | 14.85% |

## City-wise Analysis

Hyderabad has the most negative night contribution margin at -₹53.96 per night order.

## Experiment Analysis

Free-delivery group: 0.7467 night orders per assigned user.

Control group: 0.6501 night orders per assigned user.

Experiment lift: 14.85%.

## Business Recommendations

1. Optimize late-night rider costs.
2. Review night operations in Hyderabad.
3. Improve night order profitability.
4. Evaluate the free-delivery experiment.
5. Focus on customer retention.

## Conclusion

Late-night orders show strong repeat behaviour and better on-time delivery, but currently generate negative contribution margin. The business should optimize operating costs before expanding night delivery operations.

