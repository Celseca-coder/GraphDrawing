import logging
from pathlib import Path
from typing import Optional, Union

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from src.graph_config import GraphConfig
from src.utils.plot_utils import prepare_data, generate_cycle_list, handle_axis, save_plot
from src.utils.color_utils import generate_gradient_colors

logger = logging.getLogger(__name__)


def plot_bar(
    ori_df: Union[pd.DataFrame, pd.Series],
    graph_args: GraphConfig,
    save_dir: Path,
    title: Optional[str] = None,
    x_name: Optional[str] = None,
    y_name: Optional[str] = None,
    copy: bool = True,
    need_scale: bool = False,
    use_grediant: bool = False,
) -> Path:
    """绘制带有数据标签的分组柱状图, 使用原始值

    Args:
        ori_df: 原始输入数据(用于标签)
        graph_args: 绘图中的通用参数
        title: 图表标题, None 表示不设置标题
        x_name: x轴名称, None 表示设置 x 轴标签
        y_name: y轴名称, None 表示不设置 y 轴标签
        save_dir: 保存文件夹
        copy: 是否允许复制 copy
        need_scale: 是否允许复制
        use_grediant: 是否允许使用梯度

    Returns:
        图像保存的路径, 如果保存失败则返回None

    Raises:
        ValueError: 当输入数据无效时
        TypeError: 当输入数据类型不正确时
    """
    plot_df = prepare_data(ori_df, copy=copy, need_scale=need_scale)
    
    # 创建图形和坐标轴
    plt.figure(figsize=graph_args.figsize, dpi=graph_args.dpi)
    ax = plt.gca()
    
    # 维度
    n_groups = len(plot_df)  # 每个类别里有多少组（索引数）
    n_cols = len(plot_df.columns)  # 类别数（列数）
    if n_groups <= 0 or n_cols <= 0:
        raise ValueError("输入数据为空，无法绘制。")
    
    colors = generate_cycle_list(graph_args.colors, n_groups)
    
    # 黄金分割参数
    intra_ratio = 1 - 0.618
    inter_ratio = 1.0 / 0.618
    
    barsize = 1.0 / (n_groups + max(n_groups - 1, 0) * intra_ratio + inter_ratio)
    intra_gap = intra_ratio * barsize
    inter_gap = inter_ratio * barsize
    group_block_width = n_groups * barsize + max(n_groups - 1, 0) * intra_gap
    
    # y 轴范围与标签偏移
    y_min, y_max = float(np.min(plot_df.values)), float(np.max(plot_df.values))
    margin = (y_max - y_min) * graph_args.margin_aspect
    offset = margin * 0.5
    
    # 绘制每个组（索引）在各个类别（列）的位置
    for i, (idx, plot_row) in enumerate(plot_df.iterrows()):
        # 使每个类别的组块中心对齐在整数刻度 j
        # 组块起点 = j - group_block_width / 2
        positions = [
            (j - group_block_width / 2.0) + i * (barsize + intra_gap)
            for j in range(n_cols)
        ]
        
        if use_grediant:
            start_color = graph_args.colors[i % len(graph_args.colors)] if graph_args.colors else "#1f77b4"
            row_data = np.array(plot_row.values, dtype=float)
            bar_colors = generate_gradient_colors(start_color, row_data)
        else:
            bar_colors = colors[i]
        
        bars = ax.bar(
            positions,
            np.array(plot_row.values, dtype=float),
            width=barsize,
            color=bar_colors,
            label=str(idx),
            alpha=graph_args.barsalpha,
        )
        
        # 使用原始值添加数据标签
        ori_row = ori_df.loc[[idx]].iloc[0]
        for j, bar in enumerate(bars):
            ori_val = ori_row[plot_df.columns[j]]
            x_pos = bar.get_x() + bar.get_width() / 2
            y_val = bar.get_height()
            text_y = y_val + offset if y_val >= 0 else y_val - offset
            
            ax.text(
                x_pos,
                text_y,
                f"{ori_val:.2f}" if isinstance(ori_val, float) else str(ori_val),
                ha="center",
                va="bottom" if y_val >= 0 else "top",
                fontsize=graph_args.fontsize,
                bbox=dict(
                    boxstyle="round,pad=0.2",
                    facecolor="white",
                    edgecolor=colors[i],
                    alpha=0.7,
                ),
            )
    
    # x 轴刻度：每个类别的中心在整数位置
    ax.set_xticks(list(range(n_cols)))
    ax.set_xticklabels(plot_df.columns, rotation=graph_args.xtick_rotation)
    
    # y 轴范围：如果没有负值，底部从0开始
    if y_min >= 0:
        # 没有负值时，底部紧贴坐标轴（从0开始）
        ylim = (0, y_max + margin * 2)
    else:
        # 有负值时，保持原有逻辑
        ylim = (y_min - margin * 2, y_max + margin * 2)
    
    # x 轴范围：在首尾各留半个组间距
    left_edge = - group_block_width / 2.0
    right_edge = (n_cols - 1) + group_block_width / 2.0
    xlim = (left_edge - inter_gap / 2.0, right_edge + inter_gap / 2.0)
    
    handle_axis(
        ax=ax,
        n_groups=n_groups,
        graph_args=graph_args,
        xlim=xlim,
        ylim=ylim,
        x_name=x_name,
        y_name=y_name,
        title=title,
    )
    
    plt.tight_layout()
    return save_plot(
        save_dir=save_dir,
        title=title,
        dpi=graph_args.dpi,
    )