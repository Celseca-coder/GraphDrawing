"""
GraphDrawer Excel文件使用示例
展示如何从Excel文件读取数据并绘制图表
"""

import numpy as np
import pandas as pd
from pathlib import Path

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.graph_palette import GraphPalette
from src.utils.excel_utils import create_sample_excel

def example_excel_basic_usage():
    """Excel基本使用示例"""
    print("=== Excel基本使用示例 ===")
    
    # 创建保存目录
    save_dir = Path("./excel_examples_output")
    save_dir.mkdir(exist_ok=True)
    
    # 创建示例Excel文件
    excel_file = create_sample_excel("sample_data.xlsx")
    print(f"示例Excel文件已创建: {excel_file}")
    
    # 创建绘图器
    config = GraphConfig()
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    # 获取Excel文件中的工作表
    sheets = drawer.get_excel_sheets(excel_file)
    print(f"Excel文件包含工作表: {sheets}")
    
    # 读取销售数据并绘制柱状图
    sales_data = drawer.load_data_from_excel(
        file_path=excel_file,
        sheet_name="销售数据",
        index_col=0  # 使用第一列作为索引
    )
    print(f"销售数据形状: {sales_data.shape}")
    print(sales_data)
    
    result = drawer.draw_bar_chart(
        data=sales_data,
        title="季度销售数据（来自Excel）",
        x_name="季度",
        y_name="销售额（万元）",
        use_gradient=True
    )
    print(f"柱状图已保存到: {result}")
    
    # 读取学生成绩并绘制折线图
    grades_data = drawer.load_data_from_excel(
        file_path=excel_file,
        sheet_name="学生成绩",
        index_col=0  # 使用第一列作为索引
    )
    print(f"学生成绩数据形状: {grades_data.shape}")
    print(grades_data)
    
    result = drawer.draw_line_chart(
        data=grades_data,
        title="学生成绩趋势（来自Excel）",
        x_name="科目",
        y_name="成绩"
    )
    print(f"折线图已保存到: {result}")

def example_excel_advanced_usage():
    """Excel高级使用示例"""
    print("\n=== Excel高级使用示例 ===")
    
    save_dir = Path("./excel_examples_output")
    save_dir.mkdir(exist_ok=True)
    
    # 创建自定义配置
    config = GraphConfig(
        colors=GraphPalette.VIBRANT_RAINBOW.value,
        figsize=(14, 8),
        fontsize=11
    )
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    excel_file = "sample_data.xlsx"
    
    # 读取散点数据并绘制散点图
    scatter_data = drawer.load_data_from_excel(
        file_path=excel_file,
        sheet_name="散点数据"
    )
    print(f"散点数据形状: {scatter_data.shape}")
    print(scatter_data)
    
    result = drawer.draw_scatter_chart(
        data=scatter_data,
        title="散点图示例（来自Excel）",
        x_name="X轴",
        y_name="Y轴",
        size_column="大小",
        alpha=0.7
    )
    print(f"散点图已保存到: {result}")
    
    # 读取销售数据并绘制热力图
    sales_data = drawer.load_data_from_excel(
        file_path=excel_file,
        sheet_name="销售数据",
        index_col=0  # 使用第一列作为索引
    )
    
    result = drawer.draw_heatmap(
        data=sales_data,
        title="销售数据热力图（来自Excel）",
        x_name="季度",
        y_name="产品",
        cmap="viridis"
    )
    print(f"热力图已保存到: {result}")

def example_excel_data_validation():
    """Excel数据验证示例"""
    print("\n=== Excel数据验证示例 ===")
    
    save_dir = Path("./excel_examples_output")
    save_dir.mkdir(exist_ok=True)
    
    drawer = GraphDrawer(save_dir=save_dir)
    excel_file = "sample_data.xlsx"
    
    try:
        # 尝试读取不存在的列
        data = drawer.load_data_from_excel(
            file_path=excel_file,
            sheet_name="销售数据",
            index_col=0,
            usecols=["Q1", "Q2", "不存在的列"],  # 包含不存在的列
            validate=True,
            min_rows=2,
            min_cols=2
        )
        print("数据验证通过")
        
    except Exception as e:
        print(f"数据验证失败: {e}")
    
    try:
        # 读取部分数据
        data = drawer.load_data_from_excel(
            file_path=excel_file,
            sheet_name="学生成绩",
            index_col=0,
            usecols=["数学", "英语"],  # 只读取两列
            nrows=3,  # 只读取前3行
            validate=True
        )
        print(f"部分数据读取成功，形状: {data.shape}")
        print(data)
        
    except Exception as e:
        print(f"部分数据读取失败: {e}")

def example_excel_multiple_sheets():
    """多工作表处理示例"""
    print("\n=== 多工作表处理示例 ===")
    
    save_dir = Path("./excel_examples_output")
    save_dir.mkdir(exist_ok=True)
    
    config = GraphConfig(colors=GraphPalette.COOL_BLUES.value)
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    excel_file = "sample_data.xlsx"
    sheets = drawer.get_excel_sheets(excel_file)
    
    # 为每个工作表创建饼图
    for sheet_name in sheets:
        try:
            data = drawer.load_data_from_excel(
                file_path=excel_file,
                sheet_name=sheet_name,
                index_col=0
            )
            
            # 只对有多行数据的工作表创建饼图
            if len(data) > 1:
                result = drawer.draw_pie_chart(data=data)
                print(f"工作表 '{sheet_name}' 的饼图已保存，共 {len(result)} 个文件")
            else:
                print(f"工作表 '{sheet_name}' 数据不足，跳过饼图创建")
                
        except Exception as e:
            print(f"处理工作表 '{sheet_name}' 时出错: {e}")

if __name__ == "__main__":
    # 运行所有Excel示例
    example_excel_basic_usage()
    example_excel_advanced_usage()
    example_excel_data_validation()
    example_excel_multiple_sheets()
    
    print("\n所有Excel示例运行完成！请查看 excel_examples_output 目录中的结果。")
