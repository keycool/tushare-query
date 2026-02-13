import pandas as pd
import numpy as np
from typing import Dict, List, Union, Tuple
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression

class DataAnalyzer:
    """数据分析工具类
    
    提供各种数据分析功能，包括基础统计分析、数据可视化和机器学习分析
    """
    
    def __init__(self, data: pd.DataFrame):
        """初始化数据分析器
        
        Args:
            data (pd.DataFrame): 待分析的数据
        """
        self.data = data
        
    def basic_statistics(self, columns: List[str] = None) -> Dict[str, Dict[str, float]]:
        """计算基本统计指标
        
        Args:
            columns (List[str], optional): 需要分析的列名列表。默认为None，表示分析所有数值列。
            
        Returns:
            Dict[str, Dict[str, float]]: 包含各列统计指标的字典
        """
        if columns is None:
            # 只选择数值类型的列
            columns = self.data.select_dtypes(include=[np.number]).columns
            
        stats = {}
        for col in columns:
            stats[col] = {
                'mean': self.data[col].mean(),
                'std': self.data[col].std(),
                'min': self.data[col].min(),
                'max': self.data[col].max(),
                'median': self.data[col].median()
            }
        return stats
    
    def plot_line(self, x: str, y: str, title: str = None, figsize: Tuple[int, int] = (10, 6)):
        """绘制折线图
        
        Args:
            x (str): x轴数据列名
            y (str): y轴数据列名
            title (str, optional): 图表标题
            figsize (Tuple[int, int], optional): 图表大小
        """
        plt.figure(figsize=figsize)
        plt.plot(self.data[x], self.data[y])
        plt.title(title or f'{y} vs {x}')
        plt.xlabel(x)
        plt.ylabel(y)
        plt.grid(True)
        plt.show()
        
    def plot_candlestick(self, date_col: str, open_col: str, high_col: str, 
                        low_col: str, close_col: str, figsize: Tuple[int, int] = (12, 6)):
        """绘制K线图
        
        Args:
            date_col (str): 日期列名
            open_col (str): 开盘价列名
            high_col (str): 最高价列名
            low_col (str): 最低价列名
            close_col (str): 收盘价列名
            figsize (Tuple[int, int], optional): 图表大小
        """
        import mplfinance as mpf
        
        # 将数据转换为mplfinance所需的格式
        df = self.data.copy()
        df.set_index(pd.to_datetime(df[date_col]), inplace=True)
        df = df[[open_col, high_col, low_col, close_col]]
        df.columns = ['Open', 'High', 'Low', 'Close']
        
        # 绘制K线图
        mpf.plot(df, type='candle', style='charles',
                title='K线图',
                ylabel='价格',
                volume=False,
                figsize=figsize)
    
    def perform_clustering(self, features: List[str], n_clusters: int = 3) -> np.ndarray:
        """执行聚类分析
        
        Args:
            features (List[str]): 用于聚类的特征列名列表
            n_clusters (int, optional): 聚类数量
            
        Returns:
            np.ndarray: 聚类标签
        """
        # 数据标准化
        scaler = StandardScaler()
        X = scaler.fit_transform(self.data[features])
        
        # 执行K-means聚类
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        labels = kmeans.fit_predict(X)
        
        return labels
    
    def linear_regression(self, X_cols: List[str], y_col: str) -> Tuple[float, float]:
        """执行线性回归分析
        
        Args:
            X_cols (List[str]): 自变量列名列表
            y_col (str): 因变量列名
            
        Returns:
            Tuple[float, float]: (R方值, 均方误差)
        """
        X = self.data[X_cols]
        y = self.data[y_col]
        
        model = LinearRegression()
        model.fit(X, y)
        
        r2 = model.score(X, y)
        mse = np.mean((y - model.predict(X)) ** 2)
        
        return r2, mse
    
    def correlation_matrix(self, columns: List[str] = None, figsize: Tuple[int, int] = (10, 8)):
        """绘制相关性矩阵热力图
        
        Args:
            columns (List[str], optional): 需要分析的列名列表
            figsize (Tuple[int, int], optional): 图表大小
        """
        if columns is None:
            # 只选择数值类型的列
            columns = self.data.select_dtypes(include=[np.number]).columns
            
        corr = self.data[columns].corr()
        
        plt.figure(figsize=figsize)
        sns.heatmap(corr, annot=True, cmap='coolwarm', center=0)
        plt.title('相关性矩阵')
        plt.show()

if __name__ == '__main__':
    # 使用示例
    # 创建示例数据
    data = pd.DataFrame({
        'date': pd.date_range(start='2024-01-01', periods=10),
        'price': np.random.randn(10).cumsum() + 100,
        'volume': np.random.randint(1000, 10000, 10)
    })
    
    analyzer = DataAnalyzer(data)
    
    # 基本统计分析
    print("基本统计指标：")
    print(analyzer.basic_statistics(['price', 'volume']))
    
    # 绘制折线图
    analyzer.plot_line('date', 'price', '价格走势图')
