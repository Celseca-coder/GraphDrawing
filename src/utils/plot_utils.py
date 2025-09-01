import logging
from itertools import islice, cycle
from pathlib import Path
from typing import Optional, Tuple, Union, List, Any

import matplotlib
import pandas as pd
import matplotlib.pyplot as plt

from src.utils.data_utils import minmax_scale
from src.graph_config import GraphConfig

logger = logging.getLogger(__name__)


def prepare_data(
    df: Union[pd.DataFrame, pd.Series],
    copy: bool = True,
    need_scale: bool = True,
    graph_args: GraphConfig = GraphConfig(),
) -> pd.DataFrame:
    """准备绘图数据并设置中文字体

    Args:
        df: 原始输入数据
        copy: 是否允许复制
        need_scale: 是否需要将数据放缩到 (0-1)
        graph_args: 绘图的配置
        
    Returns:
        Optional[pd.DataFrame]: 准备好的数据
    """
    matplotlib.rcParams["font.family"] = graph_args.font
    
    process_df = df.copy() if copy else df
    if isinstance(df, pd.Series):
        logger.debug(f"将一维 df 处理成二维 df")
        process_df = process_df.to_frame()
    
    if need_scale:
        return minmax_scale(process_df)
    
    return process_df


def generate_cycle_list(ori_list: List[Any], n) -> List[Any]:
    """通过循环或者截断获取指定大小的颜色数组

    Args:
        ori_list: 原本的列表
        n: 需要循环处理的列表

    Returns:
        包含指定数量颜色的循环列表
    """
    if n > len(ori_list):
        return list(islice(cycle(ori_list), n))
    
    return ori_list[:n]

def handle_axis(
    ax,
    n_groups: int,
    graph_args: GraphConfig,
    x_name: Optional[str] = None,
    y_name: Optional[str] = None,
    title: Optional[str] = None,
    xlim: Optional[Tuple[float, float]] = None,
    ylim: Optional[Tuple[float, float]] = None,
) -> None:
    """设置坐标轴标签和图表标题

    Args:
        ax: matplotlib坐标轴对象
        n_groups: 组数
        graph_args: PlotArgs对象, 包含边距比例等参数
        title: 图表标题, None 表示不设置标题
        x_name: x轴名称, None 表示设置 x 轴标签
        y_name: y轴名称, None 表示不设置 y 轴标签
        xlim: x轴范围默认为None
        ylim: y轴范围默认为None
    """
    # 设置坐标轴标签和标题
    if x_name:
        ax.set_xlabel(x_name)
    if y_name:
        ax.set_ylabel(y_name)
    if title:
        ax.set_title(title)
    
    # 添加图例
    if n_groups >= 1:
        ax.legend(
            title="组别",
            loc="upper left" if n_groups <= 6 else "best",
            framealpha=graph_args.framealpha,
        )
    
    ax.grid(axis="both", linestyle="--", alpha=graph_args.gridalpha)
    
    if xlim is not None:
        ax.set_xlim(xlim)
    if ylim is not None:
        ax.set_ylim(ylim)


def save_plot(
    save_dir: Path,
    title: Optional[str],
    dpi: int,
) -> Path:
    """将图表保存到指定目录

    Args:
        save_dir: 保存文件夹
        title: 包含保存目录路径等通用参数
        dpi: 就是 dpi
        
    Returns:
        保存的图表路径
    """
    # 确保目录存在
    if save_dir and save_dir.exists():
        logger.debug(f"创建目录: {save_dir}")
        save_dir.mkdir(parents=True, exist_ok=True)
    
    save_path = save_dir / (
        f'{title.replace(" ", "_")}.png'
        if title
        else "Unnamed_Chart.png"
    )
    
    plt.savefig(save_path, dpi=dpi, bbox_inches="tight")
    plt.close()
    
    return save_path
