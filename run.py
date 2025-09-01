import sys
import logging
from pathlib import Path

import numpy as np
import pandas as pd

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig


logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] [%(module)s:%(lineno)d] %(message)s",
    stream=sys.stdout
)

logger = logging.getLogger(__name__)

def test_graph_drawer_functions(save_dir: str = "./test_output"):
    """
    测试GraphDrawer类的三个绘图函数
    1. 生成随机数组
    2. 调用绘图函数生成图像
    """
    print("开始测试GraphDrawer类...")
    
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
    
    # 创建GraphDrawer实例
    config = GraphConfig()
    drawer = GraphDrawer(save_dir=save_path, config=config)
    
    # 测试draw_bar_chart方法
    try:
        result = drawer.draw_bar_chart(
            data=df,
            title="测试柱状图",
            x_name="类别",
            y_name="数值",
            copy=True,
            need_scale=False,
            use_gradient=True
        )
        print(f"draw_bar_chart 方法执行完成，保存路径: {result}")
    except Exception as e:
        print(f"draw_bar_chart 方法执行出错: {e}")
    
    # 测试draw_line_chart方法
    try:
        result = drawer.draw_line_chart(
            data=df,
            title="测试折线图",
            x_name="类别",
            y_name="数值",
            copy=True,
            need_scale=False,
            use_gradient=False
        )
        print(f"draw_line_chart 方法执行完成，保存路径: {result}")
    except Exception as e:
        print(f"draw_line_chart 方法执行出错: {e}")
    
    # 测试draw_pie_chart方法
    try:
        result = drawer.draw_pie_chart(
            data=df
        )
        print(f"draw_pie_chart 方法执行完成，保存路径: {result}")
    except Exception as e:
        print(f"draw_pie_chart 方法执行出错: {e}")
    
    print("GraphDrawer测试完成")
    
if __name__ == "__main__":
    test_graph_drawer_functions()