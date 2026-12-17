import matplotlib.pyplot as plt

categories = [
    'Housing', 
    'Leisure & Education', 
    'Food & Supplies', 
    'Transport & Parking', 
    'Insurance', 
    'Subscriptions & Media'
]
totals = [4200.00, 3088.02, 2092.40, 930.00, 555.00, 156.93]

plt.figure(figsize=(10, 6))
bars = plt.barh(categories[::-1], totals[::-1], color='#1f77b4')
plt.title('Total Spending by Category over 3 Months (€)', fontsize=14, fontweight='bold')
plt.xlabel('Amount (€)', fontsize=12)
plt.grid(axis='x', linestyle='--', alpha=0.7)

for bar in bars:
    width = bar.get_width()
    plt.text(width + 50, bar.get_y() + bar.get_height()/2, f'€{width:,.2f}', 
             va='center', ha='left', fontsize=10)

plt.xlim(0, 4800)

plt.savefig("chart.png")

plt.show()
