import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('Amazon Sale Report.csv')

data['Total'] = data['Qty'] * data['Amount']

total_sales = data['Total'].sum()
average_sales = data['Total'].mean()
top_product = data.groupby('SKU')['Total'].sum().idxmax()

print(f'Total Sales: {total_sales}')
print(f'Average Sales: {average_sales}')
print(f'Top Product: {top_product}')

sales_by_product = data.groupby('SKU')['Total'].sum()

top_sales = sales_by_product.sort_values(ascending=False).head(20)

plt.figure(figsize=(8, 6))
top_sales.plot(kind='barh')
plt.title('Top 20 Sales by Product')
plt.xlabel('Total Sales')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig('sales_chart.png')
plt.close()

with pd.ExcelWriter('amazon_sales_report.xlsx', engine='openpyxl') as writer:
  data.to_excel(writer, sheet_name='Raw Data', index=False)
  
  summary_data = pd.DataFrame({
    'Metric': ['Total Sales', 'Average Sales', 'Top Product'],
    'Value': [total_sales, average_sales, top_product]
  })
  summary_data.to_excel(writer, sheet_name='Summary', index=False)
  
print('Report successfully generated!')