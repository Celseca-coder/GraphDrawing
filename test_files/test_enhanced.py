import sys
import logging
from pathlib import Path

import numpy as np
import pandas as pd

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.graph_palette import GraphPalette

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] [%(module)s:%(lineno)d] %(message)s",
    stream=sys.stdout
)

logger = logging.getLogger(__name__)

def test_all_graph_types(save_dir: str = "./test_output"):
    """
    测试GraphDrawer类的所有绘图函数
    包括原有的柱状图、折线图、饼图，以及新增的散点图和热力图
    """
    print("开始测试GraphDrawer类的所有功能...")
    
    # 创建保存目录
    save_path = Path(save_dir)
    save_path.mkdir(exist_ok=True)
    
    # 生成随机测试数据
    np.random.seed(42)  # 设置随机种子确保结果可重现
    data = np.random.rand(3, 5) * 100  # 生成3行5列的随机数据
    
    # 创建DataFrame
    df = pd.DataFrame(
        data,
        index=['系列A', '系列B', '系列C'],
        columns=['类别1', '类别2', '类别3', '类别4', '类别5'])
    
    # 创建散点图数据
    scatter_data = pd.DataFrame({
        'X值': np.random.rand(20) * 100,
        'Y值': np.random.rand(20) * 100,
        '大小': np.random.rand(20) * 50 + 10
    })
    
    # 测试不同的调色板
    palettes = [
        GraphPalette.TIMELESS_PROFESSIONAL,
        GraphPalette.VIBRANT_RAINBOW,
        GraphPalette.COOL_BLUES,
        GraphPalette.WARM_ORANGES
    ]
    
    for i, palette in enumerate(palettes):
        print(f"\n测试调色板: {palette.name}")
        
        # 创建配置
        config = GraphConfig()
        config.colors = palette.value
        
        # 创建GraphDrawer实例
        drawer = GraphDrawer(save_dir=save_path, config=config)
        
        # 测试柱状图
        try:
            result = drawer.draw_bar_chart(
                data=df,
                title=f"柱状图测试 - {palette.name}",
                x_name="类别",
                y_name="数值",
                copy=True,
                need_scale=False,
                use_gradient=True
            )
            print(f"✓ 柱状图生成成功: {result}")
        except Exception as e:
            print(f"✗ 柱状图生成失败: {e}")
        
        # 测试折线图
        try:
            result = drawer.draw_line_chart(
                data=df,
                title=f"折线图测试 - {palette.name}",
                x_name="类别",
                y_name="数值",
                copy=True,
                need_scale=False,
                use_gradient=False
            )
            print(f"✓ 折线图生成成功: {result}")
        except Exception as e:
            print(f"✗ 折线图生成失败: {e}")
        
        # 测试饼图
        try:
            result = drawer.draw_pie_chart(data=df)
            print(f"✓ 饼图生成成功: {len(result)} 个文件")
        except Exception as e:
            print(f"✗ 饼图生成失败: {e}")
        
        # 测试散点图
        try:
            result = drawer.draw_scatter_chart(
                data=scatter_data,
                title=f"散点图测试 - {palette.name}",
                x_name="X轴",
                y_name="Y轴",
                size_column="大小",
                alpha=0.8
            )
            print(f"✓ 散点图生成成功: {result}")
        except Exception as e:
            print(f"✗ 散点图生成失败: {e}")
        
        # 测试热力图
        try:
            result = drawer.draw_heatmap(
                data=df,
                title=f"热力图测试 - {palette.name}",
                x_name="类别",
                y_name="系列",
                cmap="viridis"
            )
            print(f"✓ 热力图生成成功: {result}")
        except Exception as e:
            print(f"✗ 热力图生成失败: {e}")
    
    print("\n所有测试完成！")

def test_custom_config():
    """测试自定义配置"""
    print("\n测试自定义配置...")
    
    save_path = Path("./test_output")
    save_path.mkdir(exist_ok=True)
    
    # 创建自定义配置
    custom_config = GraphConfig(
        figsize=(16, 10),
        dpi=150,
        fontsize=12,
        font="Microsoft YaHei",
        colors=GraphPalette.VIBRANT_RAINBOW.value,
        gridalpha=0.3,
        framealpha=0.8,
        linewidth=2.0,
        markersize=6.0,
        scatter_size=80.0,
        scatter_alpha=0.6
    )
    
    # 创建数据
    data = np.random.rand(4, 6) * 100
    df = pd.DataFrame(
        data,
        index=['产品A', '产品B', '产品C', '产品D'],
        columns=['Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6']
    )
    
    drawer = GraphDrawer(save_dir=save_path, config=custom_config)
    
    # 测试自定义配置的图表
    try:
        result = drawer.draw_bar_chart(
            data=df,
            title="自定义配置柱状图",
            x_name="季度",
            y_name="销售额",
            use_gradient=True
        )
        print(f"✓ 自定义配置柱状图生成成功: {result}")
    except Exception as e:
        print(f"✗ 自定义配置柱状图生成失败: {e}")

if __name__ == "__main__":
    test_all_graph_types()
    test_custom_config()
