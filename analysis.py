#1. pandas import karo
import pandas as pd
#2. matplotlib import karo
import matplotlib.pyplot as plt
#3. os import karo - charts folder banane ke liye
import os

#4. dataset load karo
df = pd.read_csv("data/dataset.csv")

#5. charts folder banao - agar nahi hai toh
os.makedirs('charts', exist_ok=True)

##Business Overview section
#Total rows in dataset;Total Revenue (Sales ka sum);
# Total Gross Profit;Average Order Value (Sales ka mean)
print("=" * 50)
print("BUSINESS OVERVIEW")
print("=" * 50)
print(f"Total Rows        : {len(df):,}")
print(f"Shape of Table    : {df.shape}")
print(f"Total Revenue     : ${df['Sales'].sum():,.2f}")
print(f"Total Gross Profit: ${df['Gross Profit'].sum():,.2f}")
print(f"Average Order Value: ${df['Sales'].mean():.2f}")  #avg----mean()

# Chart 1 - Revenue by Region
revenue_region = df.groupby('Region')['Sales'].sum()
revenue_region.plot(kind='bar', color='steelblue')
plt.xlabel('Region')
plt.ylabel('Revenue ($)')
plt.title('Revenue by Region')
plt.tight_layout()  # title ke baad
plt.savefig('charts/1_revenue_by_region.png', bbox_inches='tight')
plt.close()
print("\n✅ Chart 1 saved: Revenue by Region")

# Chart 2 - Revenue by Product
revenue_product = df.groupby('Product Name')['Sales'].sum()
revenue_product.plot(kind='barh', color='steelblue', figsize=(10, 7))  #barh=horizontal bar
plt.xlabel('Total Sales ($)')
plt.ylabel('Product Name')
plt.title('Revenue by Product')
plt.tight_layout()  # title ke baad
plt.savefig('charts/2_revenue_by_product.png', bbox_inches='tight')
plt.close()
print("✅ Chart 2 saved: Revenue by Product")

# Chart 3 - Gross Profit by Division — bar chart
gross_division = df.groupby('Division')['Gross Profit'].sum()
gross_division.plot(kind='bar', color='mediumseagreen')
plt.xlabel('Division')
plt.ylabel('Gross Profit ($)')
plt.title('Gross Profit by Division')
plt.tight_layout()
plt.savefig('charts/3_profit_by_division.png', bbox_inches='tight')
plt.close()
print("✅ Chart 3 saved: Gross Profit by Division")

# Chart 4 - Profit Margin % by Region
# profit margin = gross profit / sales * 100 — kitna % profit aa raha hai har region se
region_margin = df.groupby('Region').apply(
    lambda x: (x['Gross Profit'].sum() / x['Sales'].sum()) * 100
)
region_margin.plot(kind='bar', color='coral')
plt.xlabel('Region')
plt.ylabel('Profit Margin (%)')
plt.title('Profit Margin % by Region')
plt.tight_layout()
plt.savefig('charts/4_profit_margin_by_region.png', bbox_inches='tight')
plt.close()
print("✅ Chart 4 saved: Profit Margin by Region")

# Chart 5 - Order Count by Ship Mode
# kitne orders har ship mode se aaye — volume analysis
ship_mode_count = df['Ship Mode'].value_counts()
ship_mode_count.plot(kind='bar', color='mediumpurple')
plt.xlabel('Ship Mode')
plt.ylabel('Number of Orders')
plt.title('Order Count by Ship Mode')
plt.tight_layout()
plt.savefig('charts/5_orders_by_ship_mode.png', bbox_inches='tight')
plt.close()
print("✅ Chart 5 saved: Order Count by Ship Mode")

# KEY INSIGHTS - calculating percentages for accurate insights
total_sales = df['Sales'].sum()
total_profit = df['Gross Profit'].sum()

pacific_sales = df.groupby('Region')['Sales'].sum()['Pacific']
gulf_sales = df.groupby('Region')['Sales'].sum()['Gulf']
pacific_pct = (pacific_sales / total_sales) * 100  # percentage formula
gulf_pct = (gulf_sales / total_sales) * 100

choc_profit = df.groupby('Division')['Gross Profit'].sum()['Chocolate']
choc_pct = (choc_profit / total_profit) * 100

top_product = df.groupby('Product Name')['Sales'].sum().idxmax()  # idxmax = highest value ka naam

# profit margin per region
best_margin_region = region_margin.idxmax()
best_margin_val = region_margin.max()

# most used ship mode
top_ship_mode = df['Ship Mode'].value_counts().idxmax()
top_ship_pct = (df['Ship Mode'].value_counts().max() / len(df)) * 100

print("\n" + "=" * 50)
print("KEY INSIGHTS & RECOMMENDATIONS")
print("=" * 50)

print(f"\n1. Pacific region leads with {pacific_pct:.1f}% of total revenue")
print(f"   → Recommendation: Increase marketing budget here — highest ROI region")

print(f"\n2. Gulf region is lowest with only {gulf_pct:.1f}% of total revenue")
print(f"   → Recommendation: Investigate distribution gaps or low demand in Gulf")

print(f"\n3. '{top_product}' is the highest revenue product")
print(f"   → Recommendation: Ensure stock availability & run promotions on this SKU")

print(f"\n4. Top 5 Wonka Bar variants dominate product revenue")
print(f"   → Recommendation: Bottom 5 products need review — discontinue or remarket")

print(f"\n5. Chocolate division drives {choc_pct:.1f}% of total gross profit")
print(f"   → Recommendation: Protect this division — any disruption = major revenue loss")

print(f"\n6. Sugar division contributes less than 1% to gross profit")
print(f"   → Recommendation: Consider discontinuing Sugar line or restructure pricing")

print(f"\n7. '{best_margin_region}' region has best profit margin at {best_margin_val:.1f}%")
print(f"   → Recommendation: Study this region's cost structure — replicate in others")

print(f"\n8. '{top_ship_mode}' is most used shipping method ({top_ship_pct:.1f}% of orders)")
print(f"   → Recommendation: Negotiate bulk shipping rates for Standard Class")

print("\n✅ Analysis Complete!")
print("📁 Charts saved to → ./charts/")