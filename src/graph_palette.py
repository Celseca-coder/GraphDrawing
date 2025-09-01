import logging
from enum import Enum

logger = logging.getLogger(__name__)


class GraphPalette(Enum):
    """颜色调色板名称枚举类"""
    
    TIMELESS_PROFESSIONAL = [
        "#403990",
        "#80A6E2",
        "#FBDD85",
        "#F46F43",
        "#CF3D3E",
        "#BFB1D0",
    ]
    SOFT_EARTH = [
        "#8F9A82",
        "#C38D6F",
        "#758DA3",
        "#D5C5A8",
        "#6F6159",
        "#A1B4B6",
    ]
    MODERN_CLARITY = [
        "#DB3124",
        "#FC8C5A",
        "#FFDF92",
        "#E6F1F3",
        "#90BEE0",
        "#4B74B2",
    ]
    RETRO_LITARATURE = [
        "#A74D4F",
        "#C6A76A",
        "#4E6E5D",
        "#F1E5D1",
        "#5B4F48",
        "#7F9AB8",
    ]
    OKABE_ITO = [
        "#E69F00",
        "#56B4E9",
        "#009E73",
        "#F0E442",
        "#0072B2",
        "#D55E00",
        "#CC79A7",
        "#000000",
    ]
    VIBRANT_RAINBOW = [
        "#FF6B6B",
        "#4ECDC4",
        "#45B7D1",
        "#96CEB4",
        "#FFEAA7",
        "#DDA0DD",
        "#98D8C8",
        "#F7DC6F",
    ]
    COOL_BLUES = [
        "#1f77b4",
        "#aec7e8",
        "#ff7f0e",
        "#ffbb78",
        "#2ca02c",
        "#98df8a",
        "#d62728",
        "#ff9896",
    ]
    WARM_ORANGES = [
        "#CB997E",
        "#DDBEA9",
        "#FDE8D5",
        "#B8B7A3",
        "#A5A58D",
        "#6B705C",
    ]

def get_palette_name_ch(palette: GraphPalette) -> str:
    """根据指定的调色板ID获取中文颜色列表

    Args:
        palette: 调色板标识符, 可以是Palette枚举, 整数或字符串名称

    Returns:
        包含指定数量中文颜色的列表
    """
    if palette == GraphPalette.TIMELESS_PROFESSIONAL:
        return "经典稳重"
    elif palette == GraphPalette.SOFT_EARTH:
        return "柔和大地"
    elif palette == GraphPalette.MODERN_CLARITY:
        return "现代清新"
    elif palette == GraphPalette.RETRO_LITARATURE:
        return "复古人文"
    elif palette == GraphPalette.OKABE_ITO:
        return "Okabe-Ito"
    elif palette == GraphPalette.VIBRANT_RAINBOW:
        return "活力彩虹"
    elif palette == GraphPalette.COOL_BLUES:
        return "清凉蓝调"
    elif palette == GraphPalette.WARM_ORANGES:
        return "温暖橙调"
    else:
        return "未知调色板"
