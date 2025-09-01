import logging

import pandas as pd

logger = logging.getLogger(__name__)


def minmax_scale(df: pd.DataFrame) -> pd.DataFrame:
    """将DataFrame数据进行 minmax 缩放
    
    1. 必须是二维DataFrame
    2. 如果是全部相同, 将会全部设置为 0.5
    
    Args:
        df: 数据

    Returns:
        经过 minmax 缩放后的数据
    
    Notes:
        输入的元素必须是二维非空DataFrame, 而且每一个元素不存在非数值元素
        
    Raises:
        ValueError: 不是二维的数据
    """
    
    # 对每一列进行min-max缩放
    for col in df.columns:
        min_val = df[col].min()
        max_val = df[col].max()
        range_val = max_val - min_val
        
        if range_val == 0:
            logger.debug(f"{col} 是完全相同的")
            df[col] = 0.5
        else:
            df[col] = (df[col] - min_val) / range_val
    
    return df
