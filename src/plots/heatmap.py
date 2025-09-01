import logging
from pathlib import Path
from typing import Optional, Union

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.graph_config import GraphConfig
from src.utils.plot_utils import prepare_data, save_plot

logger = logging.getLogger(__name__)


def plot_heatmap(
    df: pd.DataFrame,
    graph_args: GraphConfig,
    save_dir: Path,
    title: Optional[str] = None,
    x_name: Optional[str] = None,
    y_name: Optional[str] = None,
    copy: bool = True,
    need_scale: bool = False,
    cmap: str = "YlOrRd",
    annot: bool = True,
    fmt: str = ".2f",
    cbar: bool = True,
) -> Optional[Path]:
    """绘制热力图
    
    Args:
        df: 输入数据
        graph_args: 绘图配置参数
        save_dir: 保存目录
        title: 图表标题
        x_name: x轴名称
        y_name: y轴名称
        copy: 是否复制数据
        need_scale: 是否需要缩放
        cmap: 颜色映射
        annot: 是否显示数值标注
        fmt: 数值格式
        cbar: 是否显示颜色条
        
    Returns:
        保存的图片路径
    """
    plot_df = prepare_data(df, copy=copy, need_scale=need_scale)
    
    plt.figure(figsize=graph_args.figsize, dpi=graph_args.dpi)
    
    # 绘制热力图
    sns.heatmap(
        plot_df,
        annot=annot,
        fmt=fmt,
        cmap=cmap,
        cbar=cbar,
        linewidths=0.5,
        linecolor='white',
        square=False,
        xticklabels=True,
        yticklabels=True,
    )
    
    # 设置标题和轴标签
    if title:
        plt.title(title, fontsize=graph_args.fontsize + 2, pad=20)
    if x_name:
        plt.xlabel(x_name, fontsize=graph_args.fontsize)
    if y_name:
        plt.ylabel(y_name, fontsize=graph_args.fontsize)
    
    # 调整布局
    plt.tight_layout()
    
    # 保存图片
    return save_plot(save_dir, title or "热力图", graph_args.dpi)
