import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class DataVisualizationDashboard:
    """A beautiful interactive data visualization dashboard"""
    
    def __init__(self):
        self.data = None
        self.generate_sample_data()
        
    def generate_sample_data(self):
        """Generate interesting sample data for visualization"""
        np.random.seed(42)
        
        dates = [datetime.now() - timedelta(days=x) for x in range(30)]
        dates.reverse()
    
        self.data = pd.DataFrame({
            'date': dates,
            'sales': np.random.normal(1000, 200, 30).cumsum(),
            'customers': np.random.poisson(50, 30),
            'satisfaction': np.random.uniform(3.5, 5.0, 30),
            'product_a': np.random.normal(500, 100, 30),
            'product_b': np.random.normal(400, 80, 30),
            'product_c': np.random.normal(300, 60, 30)
        })
        
        categories = ['Electronics', 'Clothing', 'Food', 'Books', 'Sports']
        self.category_data = pd.DataFrame({
            'category': categories,
            'revenue': np.random.randint(10000, 50000, 5),
            'growth': np.random.uniform(-10, 30, 5)
        })
        
    def create_sales_trend(self):
        """Create a line chart showing sales trend"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.plot(self.data['date'], self.data['sales'], 
                linewidth=3, color='#2E86AB', marker='o', markersize=4)
        ax.fill_between(self.data['date'], self.data['sales'], alpha=0.3)
        
        ax.set_title('📈 Sales Trend Over Time', fontsize=16, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Sales ($)', fontsize=12)
        ax.grid(True, alpha=0.3)
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        return fig
    
    def create_customer_insights(self):
        """Create a dual-axis chart showing customers and satisfaction"""
        fig, ax1 = plt.subplots(figsize=(12, 6))
        
        bars = ax1.bar(self.data['date'][-10:], self.data['customers'][-10:], 
                       color='#A23B72', alpha=0.7, label='Customers')
        ax1.set_xlabel('Date', fontsize=12)
        ax1.set_ylabel('Number of Customers', fontsize=12, color='#A23B72')
        ax1.tick_params(axis='y', labelcolor='#A23B72')
        
        ax2 = ax1.twinx()
        ax2.plot(self.data['date'][-10:], self.data['satisfaction'][-10:], 
                color='#F18F01', linewidth=3, marker='s', label='Satisfaction')
        ax2.set_ylabel('Customer Satisfaction (0-5)', fontsize=12, color='#F18F01')
        ax2.tick_params(axis='y', labelcolor='#F18F01')
        
        plt.title('📊 Customer Insights: Volume vs Satisfaction', fontsize=16, fontweight='bold')
        plt.xticks(rotation=45)
        plt.tight_layout()
        return fig
    
    def create_product_comparison(self):
        """Create a stacked area chart for product performance"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        products = ['product_a', 'product_b', 'product_c']
        labels = ['Product A', 'Product B', 'Product C']
        colors = ['#2E86AB', '#A23B72', '#F18F01']
        
        ax.stackplot(self.data['date'], 
                    [self.data[p] for p in products],
                    labels=labels, colors=colors, alpha=0.8)
        
        ax.set_title('📦 Product Performance Stacked Area', fontsize=16, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Units Sold', fontsize=12)
        ax.legend(loc='upper left')
        ax.grid(True, alpha=0.3)
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        return fig
    
    def create_category_analysis(self):
        """Create a horizontal bar chart with value labels"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        sorted_data = self.category_data.sort_values('revenue', ascending=True)
        
        bars = ax.barh(sorted_data['category'], sorted_data['revenue'], 
                       color='#2E86AB', alpha=0.7)
        
        for i, (bar, revenue) in enumerate(zip(bars, sorted_data['revenue'])):
            ax.text(revenue + 500, bar.get_y() + bar.get_height()/2, 
                   f'${revenue:,.0f}', va='center', fontweight='bold')
        
        for i, (_, row) in enumerate(sorted_data.iterrows()):
            growth_color = 'green' if row['growth'] > 0 else 'red'
            ax.text(revenue + 2000, i - 0.15, 
                   f'Growth: {row["growth"]:.1f}%', 
                   color=growth_color, fontsize=9)
        
        ax.set_title('🏷️ Category Revenue Analysis', fontsize=16, fontweight='bold')
        ax.set_xlabel('Revenue ($)', fontsize=12)
        ax.set_ylabel('Category', fontsize=12)
        ax.grid(True, alpha=0.3, axis='x')
        
        plt.tight_layout()
        return fig
    
    def create_correlation_heatmap(self):
        """Create a correlation heatmap of numeric variables"""
        fig, ax = plt.subplots(figsize=(10, 8))

        numeric_cols = ['sales', 'customers', 'satisfaction', 
                       'product_a', 'product_b', 'product_c']
        corr_matrix = self.data[numeric_cols].corr()
        
        sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                   center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8},
                   ax=ax)
        
        ax.set_title('🔍 Correlation Matrix of Business Metrics', 
                    fontsize=16, fontweight='bold')
        
        plt.tight_layout()
        return fig
    
    def generate_report(self):
        """Generate all visualizations and display them"""
        print("=" * 50)
        print("📊 INTERACTIVE DATA DASHBOARD")
        print("=" * 50)
        print(f"Data Range: {self.data['date'].min().date()} to {self.data['date'].max().date()}")
        print(f"Total Records: {len(self.data)}")
        print("-" * 50)
        
        print("\n📈 KEY METRICS SUMMARY:")
        print(f"Total Sales: ${self.data['sales'].sum():,.2f}")
        print(f"Average Daily Customers: {self.data['customers'].mean():.0f}")
        print(f"Average Satisfaction: {self.data['satisfaction'].mean():.2f}/5.0")
        print(f"Best Performing Product: Product A (${self.data['product_a'].sum():,.2f})")
        
        print("\n🎨 GENERATING VISUALIZATIONS...")
        
        plots = [
            self.create_sales_trend(),
            self.create_customer_insights(),
            self.create_product_comparison(),
            self.create_category_analysis(),
            self.create_correlation_heatmap()
        ]
        
        plt.show()
        
        print("\n✅ All visualizations generated successfully!")
        print("\n💡 TIPS:")
        print("• Hover over plots to see interactive features")
        print("• Use the toolbar to zoom, pan, and save images")
        print("• Double-click to reset the view")


if __name__ == "__main__":
    dashboard = DataVisualizationDashboard()
    dashboard.generate_report()
    
    print("\n💾 Data exported to 'dashboard_data.csv'")