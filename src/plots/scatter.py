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


def plot_scatter(
    df: pd.DataFrame,
    graph_args: GraphConfig,
    save_dir: Path,
    title: Optional[str] = None,
    x_name: Optional[str] = None,
    y_name: Optional[str] = None,
    copy: bool = True,
    need_scale: bool = False,
    use_gradient: bool = False,
    size_column: Optional[str] = None,
    alpha: float = 0.7,
) -> Optional[Path]:
    """绘制散点图
    
    Args:
        df: 输入数据，需要至少两列数据
        graph_args: 绘图配置参数
        save_dir: 保存目录
        title: 图表标题
        x_name: x轴名称
        y_name: y轴名称
        copy: 是否复制数据
        need_scale: 是否需要缩放
        use_gradient: 是否使用渐变色
        size_column: 用于控制点大小的列名
        alpha: 透明度
        
    Returns:
        保存的图片路径
    """
    if len(df.columns) < 2:
        raise ValueError("散点图需要至少两列数据")
    
    plot_df = prepare_data(df, copy=copy, need_scale=need_scale)
    
    plt.figure(figsize=graph_args.figsize, dpi=graph_args.dpi)
    ax = plt.gca()
    
    # 获取x和y数据
    x_data = plot_df.iloc[:, 0]
    y_data = plot_df.iloc[:, 1]
    
    # 处理点大小
    if size_column and size_column in df.columns:
        sizes = df[size_column].values * 100  # 缩放点大小
    else:
        sizes = 50  # 默认大小
    
    # 处理颜色
    if use_gradient:
        colors = generate_gradient_colors(graph_args.colors[0], y_data)
    else:
        colors = graph_args.colors[0]
    
    # 绘制散点图
    scatter = ax.scatter(
        x_data, 
        y_data, 
        s=sizes, 
        c=colors, 
        alpha=alpha,
        edgecolors='black',
        linewidth=0.5
    )
    
    # 添加数据标签
    for i, (x, y) in enumerate(zip(x_data, y_data)):
        ax.annotate(
            f'{y:.2f}',
            (x, y),
            xytext=(5, 5),
            textcoords='offset points',
            fontsize=graph_args.fontsize - 2,
            alpha=0.8
        )
    
    # 设置轴标签和标题
    if x_name:
        ax.set_xlabel(x_name, fontsize=graph_args.fontsize)
    if y_name:
        ax.set_ylabel(y_name, fontsize=graph_args.fontsize)
    if title:
        ax.set_title(title, fontsize=graph_args.fontsize + 2, pad=20)
    
    # 设置网格
    if graph_args.gridalpha:
        ax.grid(True, alpha=graph_args.gridalpha)
    
    # 设置轴标签和标题
    if x_name:
        ax.set_xlabel(x_name, fontsize=graph_args.fontsize)
    if y_name:
        ax.set_ylabel(y_name, fontsize=graph_args.fontsize)
    if title:
        ax.set_title(title, fontsize=graph_args.fontsize + 2, pad=20)
    
    
    # 设置网格
    if graph_args.gridalpha:
        ax.grid(True, alpha=graph_args.gridalpha)
    
    
    # 保存图片
    return save_plot(save_dir, title or "散点图", graph_args.dpi)
