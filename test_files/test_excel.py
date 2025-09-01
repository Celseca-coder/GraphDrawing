"""
测试Excel文件读取功能
"""

import sys
import logging
from pathlib import Path

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.utils.excel_utils import create_sample_excel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_excel_functionality():
    """测试Excel功能"""
    print("开始测试Excel功能...")
    
    # 创建保存目录
    save_dir = Path("./test_excel_output")
    save_dir.mkdir(exist_ok=True)
    
    # 创建示例Excel文件
    excel_file = create_sample_excel("test_data.xlsx")
    print(f"示例Excel文件已创建: {excel_file}")
    
    # 创建绘图器
    drawer = GraphDrawer(save_dir=save_dir)
    
    # 测试获取工作表
    try:
        sheets = drawer.get_excel_sheets(excel_file)
        print(f"✓ 获取工作表成功: {sheets}")
    except Exception as e:
        print(f"✗ 获取工作表失败: {e}")
        return
    
    # 测试读取销售数据
    try:
        sales_data = drawer.load_data_from_excel(
            file_path=excel_file,
            sheet_name="销售数据",
            index_col=0
        )
        print(f"✓ 读取销售数据成功，形状: {sales_data.shape}")
        print(sales_data.head())
        
        # 绘制柱状图
        result = drawer.draw_bar_chart(
            data=sales_data,
            title="销售数据测试",
            x_name="季度",
            y_name="销售额"
        )
        print(f"✓ 柱状图生成成功: {result}")
        
    except Exception as e:
        print(f"✗ 销售数据处理失败: {e}")
    
    # 测试读取学生成绩
    try:
        grades_data = drawer.load_data_from_excel(
            file_path=excel_file,
            sheet_name="学生成绩",
            index_col=0
        )
        print(f"✓ 读取学生成绩成功，形状: {grades_data.shape}")
        print(grades_data.head())
        
        # 绘制折线图
        result = drawer.draw_line_chart(
            data=grades_data,
            title="学生成绩测试",
            x_name="科目",
            y_name="成绩"
        )
        print(f"✓ 折线图生成成功: {result}")
        
    except Exception as e:
        print(f"✗ 学生成绩处理失败: {e}")
    
    # 测试读取散点数据
    try:
        scatter_data = drawer.load_data_from_excel(
            file_path=excel_file,
            sheet_name="散点数据"
        )
        print(f"✓ 读取散点数据成功，形状: {scatter_data.shape}")
        print(scatter_data.head())
        
        # 绘制散点图
        result = drawer.draw_scatter_chart(
            data=scatter_data,
            title="散点图测试",
            x_name="X轴",
            y_name="Y轴",
            size_column="大小"
        )
        print(f"✓ 散点图生成成功: {result}")
        
    except Exception as e:
        print(f"✗ 散点数据处理失败: {e}")
    
    print("Excel功能测试完成！")

if __name__ == "__main__":
    test_excel_functionality()
