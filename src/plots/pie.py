import logging
from typing import Optional, List
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from src.graph_config import GraphConfig
from src.utils.plot_utils import save_plot, prepare_data, generate_cycle_list

logger = logging.getLogger(__name__)


def plot_pie_chart(
    df: pd.DataFrame,
    graph_args: GraphConfig,
    save_dir: Path,
) -> Optional[List[Path]]:
    """从DataFrame的行生成多个饼图
    
    为DataFrame中的每一行创建一个饼图, 每个饼图显示该行的数据分布
    自动为每个饼图分配颜色和标签饼图将保存到指定的目录中

    Args:
        df (pd.DataFrame): 输入数据, 其中每一行将用于生成一个饼图
        graph_args (GraphConfig): 绘图参数对象, 包含图形大小, DPI和保存路径等信息
        save_dir (Path): 保存图表的目录

    Returns:
        Optional[List[Path]]: 生成的饼图的保存路径列表, 如果保存失败则返回None

    Raises:
        ValueError: 当输入类型不正确
    """
    
    def make_autopct(values):
        """返回自定义函数标签的工具函数"""
        def my_autopct(pct):
            total = sum(values)
            val = int(round(pct * total / 100.0))
            return f'{pct:.1f}%\n({val:d})'
        return my_autopct
    
    plot_df = prepare_data(
        df,
        copy=False,
        need_scale=False,
        graph_args=graph_args
    )
    
    # 检查数据中是否有负值
    negative_rows = plot_df.apply(lambda row: any(x < 0 for x in row), axis=1)
    if negative_rows.any():
        raise ValueError(
            f"饼图不支持负值包含负值的行: {', '.join(df.index[negative_rows])}"
        )

    save_paths = []
    for idx, row in plot_df.iterrows():
        plt.figure(figsize=graph_args.figsize, dpi=graph_args.dpi)
        ax = plt.gca()
        
        labels = row.index.tolist()
        values = row.values
        colors = generate_cycle_list(graph_args.colors, len(labels))
        
        pie_result = ax.pie(
            np.array(values),
            labels=labels,
            autopct=make_autopct(values),
            explode=None,
            shadow=False,
            startangle=90,
            colors=colors,
            wedgeprops={"linewidth": 0},
            textprops={"fontsize": graph_args.fontsize},
            radius=1.0,  # 固定半径
            center=(0, 0),
        )
        
        # 样式设置
        if len(pie_result) >= 3:
            _, _, autotexts = pie_result
            for autotext in autotexts:
                autotext.set_color("white")
                autotext.set_fontsize(graph_args.fontsize - 1)
                autotext.set_fontweight("bold")
        
        ax.set_title(str(idx), fontsize=graph_args.fontsize + 2, pad=20)
        ax.set_xlim(-1.2, 1.2)  # 固定坐标范围
        ax.set_ylim(-1.2, 1.2)
        ax.set_aspect("equal")
        plt.axis("off")
        
        # 避免tight_layout警告
        plt.subplots_adjust(left=0.05, right=0.95, top=0.9, bottom=0.1)
        save_paths.append(save_plot(save_dir, str(idx), graph_args.dpi))
    
    return save_paths
