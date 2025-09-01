"""
GraphDrawer 使用示例
展示如何使用GraphDrawer绘制各种类型的图表
"""

import numpy as np
import pandas as pd
from pathlib import Path

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.graph_palette import GraphPalette

def example_basic_usage():
    """基本使用示例"""
    print("=== 基本使用示例 ===")
    
    # 创建保存目录
    save_dir = Path("./examples_output")
    save_dir.mkdir(exist_ok=True)
    
    # 创建基本配置
    config = GraphConfig()
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    # 准备数据
    data = pd.DataFrame({
        'Q1': [100, 120, 80],
        'Q2': [150, 130, 90],
        'Q3': [200, 140, 100],
        'Q4': [180, 160, 110]
    }, index=['产品A', '产品B', '产品C'])
    
    # 绘制柱状图
    result = drawer.draw_bar_chart(
        data=data,
        title="季度销售数据",
        x_name="季度",
        y_name="销售额（万元）",
        use_gradient=True
    )
    print(f"柱状图已保存到: {result}")
    
    # 绘制折线图
    result = drawer.draw_line_chart(
        data=data,
        title="季度销售趋势",
        x_name="季度",
        y_name="销售额（万元）"
    )
    print(f"折线图已保存到: {result}")

def example_custom_palette():
    """自定义调色板示例"""
    print("\n=== 自定义调色板示例 ===")
    
    save_dir = Path("./examples_output")
    save_dir.mkdir(exist_ok=True)
    
    # 使用活力彩虹调色板
    config = GraphConfig(colors=GraphPalette.VIBRANT_RAINBOW.value)
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    # 准备数据
    data = pd.DataFrame({
        '数学': [85, 92, 78, 88, 95],
        '英语': [90, 85, 92, 87, 89],
        '物理': [88, 90, 85, 92, 87],
        '化学': [92, 88, 90, 85, 93]
    }, index=['张三', '李四', '王五', '赵六', '钱七'])
    
    # 绘制饼图
    result = drawer.draw_pie_chart(data=data)
    print(f"饼图已保存到: {len(result)} 个文件")

def example_scatter_plot():
    """散点图示例"""
    print("\n=== 散点图示例 ===")
    
    save_dir = Path("./examples_output")
    save_dir.mkdir(exist_ok=True)
    
    config = GraphConfig()
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    # 生成散点图数据
    np.random.seed(42)
    data = pd.DataFrame({
        '身高': np.random.normal(170, 10, 50),
        '体重': np.random.normal(65, 8, 50),
        '年龄': np.random.uniform(20, 60, 50)
    })
    
    # 绘制散点图
    result = drawer.draw_scatter_chart(
        data=data,
        title="身高体重关系散点图",
        x_name="身高（cm）",
        y_name="体重（kg）",
        size_column="年龄",
        alpha=0.7
    )
    print(f"散点图已保存到: {result}")

def example_heatmap():
    """热力图示例"""
    print("\n=== 热力图示例 ===")
    
    save_dir = Path("./examples_output")
    save_dir.mkdir(exist_ok=True)
    
    config = GraphConfig()
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    # 生成相关性数据
    np.random.seed(42)
    data = pd.DataFrame({
        '数学': np.random.rand(10),
        '英语': np.random.rand(10),
        '物理': np.random.rand(10),
        '化学': np.random.rand(10),
        '生物': np.random.rand(10)
    }, index=[f'学生{i+1}' for i in range(10)])
    
    # 绘制热力图
    result = drawer.draw_heatmap(
        data=data,
        title="学生成绩热力图",
        x_name="科目",
        y_name="学生",
        cmap="RdYlBu_r"
    )
    print(f"热力图已保存到: {result}")

def example_advanced_config():
    """高级配置示例"""
    print("\n=== 高级配置示例 ===")
    
    save_dir = Path("./examples_output")
    save_dir.mkdir(exist_ok=True)
    
    # 创建高级配置
    config = GraphConfig(
        figsize=(14, 8),
        dpi=120,
        fontsize=11,
        font="SimHei",
        colors=GraphPalette.COOL_BLUES.value,
        gridalpha=0.4,
        framealpha=0.9,
        linewidth=2.5,
        markersize=8.0,
        scatter_size=100.0,
        scatter_alpha=0.6
    )
    
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    # 准备数据
    data = pd.DataFrame({
        '1月': [1200, 1500, 800, 2000],
        '2月': [1400, 1600, 900, 2200],
        '3月': [1600, 1700, 1000, 2400],
        '4月': [1800, 1800, 1100, 2600],
        '5月': [2000, 1900, 1200, 2800],
        '6月': [2200, 2000, 1300, 3000]
    }, index=['北京', '上海', '广州', '深圳'])
    
    # 绘制图表
    result = drawer.draw_bar_chart(
        data=data,
        title="各城市月度销售数据对比",
        x_name="月份",
        y_name="销售额（万元）",
        use_gradient=True
    )
    print(f"高级配置柱状图已保存到: {result}")

if __name__ == "__main__":
    # 运行所有示例
    example_basic_usage()
    example_custom_palette()
    example_scatter_plot()
    example_heatmap()
    example_advanced_config()
    
    print("\n所有示例运行完成！请查看 examples_output 目录中的结果。")
