import colorsys
from typing import List
import numpy as np

def generate_gradient_colors(
    start_color: str,
    data: np.ndarray
) -> List[str]:
    """产生渐变色数组

    Args:
        start_color: 开始的颜色
        data: 完整的数据, 通过 min-max 进行插值

    Returns:
        经过插值后的颜色
    
    Notes:
        请确保输入的是正确的十六进制颜色
    """
    start_int = _hex2int(start_color)
    r = ((start_int >> 16) & 0xFF) / 255.0
    g = ((start_int >> 8) & 0xFF) / 255.0
    b = (start_int & 0xFF) / 255.0
    
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    
    h_end = h
    s_end = max(0.3, s * 0.7)
    v_end = max(0.35, v * 0.5)
    
    r_end, g_end, b_end = colorsys.hsv_to_rgb(h_end, s_end, v_end)
    end_int = (int(r_end * 255) << 16) + (int(g_end * 255) << 8) + int(b_end * 255)
    
    start_r = (start_int >> 16) & 0xFF
    start_g = (start_int >> 8) & 0xFF
    start_b = start_int & 0xFF
    
    end_r = (end_int >> 16) & 0xFF
    end_g = (end_int >> 8) & 0xFF
    end_b = end_int & 0xFF
    
    data_min = float(np.min(data))
    data_max = float(np.max(data))
    
    # 避免除零错误
    if data_max == data_min:
        normalized_data = np.zeros_like(data)
    else:
        normalized_data = (data - data_min) / (data_max - data_min)
    
    # 生成渐变色
    colors = []
    for val in normalized_data:
        # 根据归一化值插值计算RGB分量
        r = int(start_r + (end_r - start_r) * val)
        g = int(start_g + (end_g - start_g) * val)
        b = int(start_b + (end_b - start_b) * val)
        
        color_int = (r << 16) + (g << 8) + b
        colors.append(_int2hex(color_int))
    
    return colors

def check_colors(colors: List[str]) -> bool:
    """检查给定的颜色字符串是否为有效的十六进制颜色

    Args:
        colors: 颜色字符串

    Returns:
        颜色是否有效
    """
    return all(color.startswith("#") and len(colors) == 7 for color in colors)

def _hex2int(hex_color: str) -> int:
    """将十六进制的颜色转为 int
    
    Args:
        hex_color: 十六进制颜色

    Returns:
        int
    """
    return int(hex_color[1:], 16)

def _int2hex(int_color: int) -> str:
    """将 int 颜色转为十六进制颜色
    
    Args:
        int_color: int 颜色

    Returns:
        十六进制颜色
    """
    hex_str = format(int_color, '06x')
    return "#" + hex_str
