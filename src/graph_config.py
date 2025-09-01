import logging
from dataclasses import dataclass, field
from typing import Optional, Tuple, List

from src.graph_palette import GraphPalette


logger = logging.getLogger(__name__)

def get_default_colors() -> List[str]:
    return GraphPalette.TIMELESS_PROFESSIONAL.value

@dataclass
class GraphConfig:
    """绘图配置类

    Attributes:
        colors: 颜色的列表
        figsize: 图表尺寸
        dpi: 绘图分辨率
        fontsize: 字体大小
        margin_aspect: 边距比例
        gridalpha: 网格透明度, None 表示不需要网格
        framealpha: 图框透明度, None 表示不需要图框
        barlim: 柱子的限制范围默认为(0.1, 0.2)
        xtick_rotation: x轴刻度标签的旋转角度默认为30
        barsalpha: 柱子的透明度默认为0.9
        baraspect: 每组柱子之间的间隔空间默认为0.8
        linewidth (float): 绘图的线宽默认为1.5
        markersize (float): 绘图的标记大小默认为4.0
    """
    
    colors: List[str] = field(default_factory=get_default_colors)
    figsize: Tuple[int, int] = (12, 8)
    dpi: int = 100
    fontsize: int = 9
    font: str = "SimHei"
    margin_aspect: float = 0.1
    gridalpha: Optional[float] = 0.5
    framealpha: Optional[float] = 0.7
    barlim: Tuple[float, float] = (0, 1)
    xtick_rotation: float = 30.0
    barsalpha: float = 0.9
    baraspect: float = 0.8
    linewidth: float = 1.5
    markersize: float = 4.0
    scatter_size: float = 50.0
    scatter_alpha: float = 0.7
    heatmap_cmap: str = "YlOrRd"
    heatmap_annot: bool = True
    heatmap_fmt: str = ".2f"
    heatmap_cbar: bool = True
