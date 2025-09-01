import logging
from typing import Optional
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from src.graph_config import GraphConfig
from src.utils.plot_utils import prepare_data, generate_cycle_list, handle_axis, save_plot
from src.utils.color_utils import generate_gradient_colors

logger = logging.getLogger(__name__)


def plot_multiline_chart(
    df: pd.DataFrame,
    graph_args: GraphConfig,
    save_dir: Path,
    title: Optional[str] = None,
    x_name: Optional[str] = None,
    y_name: Optional[str] = None,
    copy: bool = True,
    need_scale: bool = False,
    use_gradient: bool = False,
) -> Optional[Path]:
    """绘制带数据标签的多线图

    此函数接收一个DataFrame, 其中每行代表一个数据系列,
    自动为不同组分配不同的颜色和标记样式, 支持数据归一化,
    并返回保存的图像路径

    Args:
        df: 原始输入数据(用于标签)
        graph_args: 绘图中的通用参数
        save_dir: 保存图表的目录
        title: 图表标题, None 表示不设置标题
        x_name: x轴名称, None 表示设置 x 轴标签
        y_name: y轴名称, None 表示不设置 y 轴标签
        copy: 是否允许复制数据
        need_scale: 是否需要将数据放缩到 (0-1)
        use_gradient: 是否使用渐变色

    Returns:
        Optional[Path]: 图像保存的路径, 如果保存失败则返回None

    Raises:
        ValueError: 当输入数据无效或为空时
        TypeError: 当输入数据类型不正确时
    """
    # 数据准备和验证
    plot_df = prepare_data(
        df,
        copy=copy,
        need_scale=need_scale,
        graph_args=graph_args
    )
    
    if plot_df is None or plot_df.empty:
        raise ValueError("输入数据为空或无效")
    
    plt.figure(figsize=graph_args.figsize, dpi=graph_args.dpi)
    ax = plt.gca()
    
    x_labels = plot_df.columns.tolist()
    x_positions = range(len(x_labels))
    n_groups = len(plot_df)
    
    # 颜色映射
    colors = generate_cycle_list(graph_args.colors, n_groups)
    
    # 标记和线条样式配置
    markers = generate_cycle_list(ori_list=["o", "s", "^", "D", "v", "<", ">", "p", "*", "h"], n=n_groups)
    linestyles = generate_cycle_list(ori_list=["-", "--", "-.", ":"], n=n_groups)
    
    # 使用归一化数据但原始标签绘制每个数据系列
    for i, (idx, plot_row) in enumerate(plot_df.iterrows()):
        marker = markers[i]
        linestyle = linestyles[i]
        
        line_colors = colors[i]
        
        ax.plot(
            x_positions,
            np.array(plot_row.values, dtype=float),
            color=line_colors,
            marker=marker,
            linestyle=linestyle,
            linewidth=graph_args.linewidth,
            markersize=graph_args.markersize,
            label=str(idx),
        )
        
        ori_row = df.loc[[idx]].iloc[0]
        for j, ori_val in enumerate(ori_row.values):
            data_range = float(np.max(plot_df.values)) - float(np.min(plot_df.values))
            y_offset = 0.05 * data_range if data_range > 0 else 0.05
            y_val = plot_row.values[j]
            y_text = y_val + y_offset
            
            ax.text(
                j,
                y_text,
                f"{ori_val:.2f}" if isinstance(ori_val, float) else str(ori_val),
                ha="center",
                va="bottom",
                fontsize=graph_args.fontsize,
                color=colors[i],
                bbox=dict(
                    boxstyle="round,pad=0.2",
                    facecolor="white",
                    edgecolor=colors[i],
                    alpha=0.7,
                ),
            )
    
    # 配置x轴刻度和标签
    ax.set_xticks(x_positions)
    ax.set_xticklabels(x_labels, rotation=graph_args.xtick_rotation, ha="right")
    
    y_min, y_max = float(np.min(plot_df.values)), float(np.max(plot_df.values))
    margin = (y_max - y_min) * graph_args.margin_aspect
    ylim = (y_min - margin, y_max + margin)
    handle_axis(
        ax,
        n_groups,
        graph_args,
        x_name=x_name,
        y_name=y_name,
        title=title,
        ylim=ylim,
        xlim=(-0.5, len(x_labels) - 0.5)
    )
    
    # 调整布局并保存
    plt.tight_layout()
    return save_plot(
        save_dir=save_dir,
        title=title,
        dpi=graph_args.dpi,
    )

