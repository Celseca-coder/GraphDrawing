"""
GraphDrawer 实际使用示例
展示如何处理新的Excel表格并进行可视化
"""

import pandas as pd
from pathlib import Path

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.graph_palette import GraphPalette

def 处理新Excel表格():
    """演示如何处理新的Excel表格"""
    print("=== 处理新Excel表格示例 ===")
    
    # 1. 创建保存目录
    save_dir = Path("./实际使用输出")
    save_dir.mkdir(exist_ok=True)
    
    # 2. 创建绘图器
    drawer = GraphDrawer(save_dir=save_dir)
    
    # 3. 指定您的Excel文件路径
    excel_file = "sample_data.xlsx"  # 替换为您的Excel文件路径
    
    try:
        # 4. 查看Excel文件包含哪些工作表
        sheets = drawer.get_excel_sheets(excel_file)
        print(f"Excel文件包含工作表: {sheets}")
        
        # 5. 读取数据并绘制图表
        for sheet_name in sheets:
            print(f"\n处理工作表: {sheet_name}")
            
            # 读取数据
            data = drawer.load_data_from_excel(
                file_path=excel_file,
                sheet_name=sheet_name,
                index_col=0  # 使用第一列作为索引
            )
            
            print(f"数据形状: {data.shape}")
            print("数据预览:")
            print(data.head())
            
            # 根据数据特点选择合适的图表类型
            if "销售" in sheet_name or "收入" in sheet_name:
                # 销售数据适合柱状图
                result = drawer.draw_bar_chart(
                    data=data,
                    title=f"{sheet_name}柱状图",
                    x_name="类别",
                    y_name="数值",
                    use_gradient=True
                )
                print(f"✓ 柱状图已保存: {result}")
                
            elif "成绩" in sheet_name or "分数" in sheet_name:
                # 成绩数据适合折线图
                result = drawer.draw_line_chart(
                    data=data,
                    title=f"{sheet_name}趋势图",
                    x_name="科目",
                    y_name="成绩"
                )
                print(f"✓ 折线图已保存: {result}")
                
            elif len(data.columns) >= 3:
                # 多列数据可以尝试散点图
                result = drawer.draw_scatter_chart(
                    data=data,
                    title=f"{sheet_name}散点图",
                    x_name=data.columns[0],
                    y_name=data.columns[1],
                    size_column=data.columns[2] if len(data.columns) > 2 else None
                )
                print(f"✓ 散点图已保存: {result}")
            
            # 为所有数据创建热力图
            result = drawer.draw_heatmap(
                data=data,
                title=f"{sheet_name}热力图",
                x_name="列",
                y_name="行"
            )
            print(f"✓ 热力图已保存: {result}")
            
    except Exception as e:
        print(f"处理Excel文件时出错: {e}")

def 自定义配置绘图():
    """演示如何使用自定义配置进行绘图"""
    print("\n=== 自定义配置绘图示例 ===")
    
    save_dir = Path("./实际使用输出")
    save_dir.mkdir(exist_ok=True)
    
    # 创建自定义配置
    config = GraphConfig(
        figsize=(16, 10),  # 大尺寸图表
        dpi=150,           # 高分辨率
        fontsize=12,       # 大字体
        font="SimHei",     # 中文字体
        colors=GraphPalette.VIBRANT_RAINBOW.value,  # 活力彩虹调色板
        gridalpha=0.3,     # 网格透明度
        linewidth=2.5,     # 粗线条
        markersize=8.0     # 大标记
    )
    
    drawer = GraphDrawer(save_dir=save_dir, config=config)
    
    # 读取数据
    excel_file = "sample_data.xlsx"
    data = drawer.load_data_from_excel(
        file_path=excel_file,
        sheet_name="销售数据",
        index_col=0
    )
    
    # 使用自定义配置绘制图表
    result = drawer.draw_bar_chart(
        data=data,
        title="自定义配置销售数据图",
        x_name="季度",
        y_name="销售额（万元）",
        use_gradient=True
    )
    print(f"✓ 自定义配置图表已保存: {result}")

def 批量处理多个Excel文件():
    """演示如何批量处理多个Excel文件"""
    print("\n=== 批量处理多个Excel文件示例 ===")
    
    save_dir = Path("./批量处理输出")
    save_dir.mkdir(exist_ok=True)
    
    drawer = GraphDrawer(save_dir=save_dir)
    
    # 假设有多个Excel文件
    excel_files = ["sample_data.xlsx", "test_data.xlsx"]  # 替换为您的文件列表
    
    for excel_file in excel_files:
        try:
            print(f"\n处理文件: {excel_file}")
            
            # 获取工作表
            sheets = drawer.get_excel_sheets(excel_file)
            
            for sheet_name in sheets:
                print(f"  处理工作表: {sheet_name}")
                
                # 读取数据
                data = drawer.load_data_from_excel(
                    file_path=excel_file,
                    sheet_name=sheet_name,
                    index_col=0
                )
                
                # 为每个工作表创建多种图表
                # 柱状图
                result = drawer.draw_bar_chart(
                    data=data,
                    title=f"{excel_file}_{sheet_name}_柱状图",
                    use_gradient=True
                )
                
                # 折线图
                result = drawer.draw_line_chart(
                    data=data,
                    title=f"{excel_file}_{sheet_name}_折线图"
                )
                
                # 热力图
                result = drawer.draw_heatmap(
                    data=data,
                    title=f"{excel_file}_{sheet_name}_热力图"
                )
                
                print(f"    ✓ 完成 {sheet_name} 的图表生成")
                
        except Exception as e:
            print(f"处理文件 {excel_file} 时出错: {e}")

def 数据预处理和验证():
    """演示如何进行数据预处理和验证"""
    print("\n=== 数据预处理和验证示例 ===")
    
    save_dir = Path("./预处理输出")
    save_dir.mkdir(exist_ok=True)
    
    drawer = GraphDrawer(save_dir=save_dir)
    
    excel_file = "sample_data.xlsx"
    
    try:
        # 读取数据并进行验证
        data = drawer.load_data_from_excel(
            file_path=excel_file,
            sheet_name="销售数据",
            index_col=0,
            validate=True,  # 启用数据验证
            min_rows=2,     # 至少2行
            min_cols=2      # 至少2列
        )
        
        print("数据验证通过！")
        print(f"数据形状: {data.shape}")
        print("数据类型:")
        print(data.dtypes)
        
        # 数据预处理：处理缺失值
        if data.isnull().any().any():
            print("发现缺失值，进行填充...")
            data = data.fillna(0)  # 用0填充缺失值
        
        # 数据预处理：数据类型转换
        numeric_cols = data.select_dtypes(include=['number']).columns
        print(f"数值列: {list(numeric_cols)}")
        
        # 绘制预处理后的数据
        result = drawer.draw_bar_chart(
            data=data,
            title="预处理后的销售数据",
            use_gradient=True
        )
        print(f"✓ 预处理后的图表已保存: {result}")
        
    except Exception as e:
        print(f"数据预处理时出错: {e}")

if __name__ == "__main__":
    # 运行所有实际使用示例
    处理新Excel表格()
    自定义配置绘图()
    批量处理多个Excel文件()
    数据预处理和验证()
    
    print("\n所有实际使用示例运行完成！")
    print("请查看相应的输出目录中的图表文件。")
