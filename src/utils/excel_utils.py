import logging
from pathlib import Path
from typing import Optional, Union, Dict, Any

import pandas as pd

logger = logging.getLogger(__name__)


def read_excel_data(
    file_path: Union[str, Path],
    sheet_name: Optional[Union[str, int]] = 0,
    header: Optional[Union[int, list]] = 0,
    index_col: Optional[Union[int, str, list]] = None,
    usecols: Optional[Union[str, list, int]] = None,
    skiprows: Optional[Union[int, list]] = None,
    nrows: Optional[int] = None,
) -> pd.DataFrame:
    """
    从Excel文件读取数据并转换为DataFrame
    
    Args:
        file_path: Excel文件路径
        sheet_name: 工作表名称或索引，默认为0（第一个工作表）
        header: 表头行索引，默认为0（第一行作为表头）
        index_col: 索引列，默认为None
        usecols: 要读取的列，默认为None（读取所有列）
        skiprows: 要跳过的行数，默认为None
        nrows: 要读取的行数，默认为None（读取所有行）
        
    Returns:
        pd.DataFrame: 读取的数据
        
    Raises:
        FileNotFoundError: 文件不存在时
        ValueError: 文件格式不正确时
        Exception: 其他读取错误时
    """
    try:
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Excel文件不存在: {file_path}")
        
        if not file_path.suffix.lower() in ['.xlsx', '.xls']:
            raise ValueError(f"不支持的文件格式: {file_path.suffix}，仅支持.xlsx和.xls文件")
        
        # 读取Excel文件
        df = pd.read_excel(
            file_path,
            sheet_name=sheet_name,
            header=header,
            index_col=index_col,
            usecols=usecols,
            skiprows=skiprows,
            nrows=nrows,
            engine='openpyxl'
        )
        
        logger.info(f"成功从 {file_path} 读取数据，形状: {df.shape}")
        return df
        
    except Exception as e:
        logger.error(f"读取Excel文件时出错: {e}")
        raise


def get_excel_sheet_names(file_path: Union[str, Path]) -> list:
    """
    获取Excel文件中的所有工作表名称
    
    Args:
        file_path: Excel文件路径
        
    Returns:
        list: 工作表名称列表
    """
    try:
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Excel文件不存在: {file_path}")
        
        # 读取所有工作表名称
        excel_file = pd.ExcelFile(file_path, engine='openpyxl')
        sheet_names = excel_file.sheet_names
        
        logger.info(f"Excel文件 {file_path} 包含工作表: {sheet_names}")
        return sheet_names
        
    except Exception as e:
        logger.error(f"获取工作表名称时出错: {e}")
        raise


def validate_excel_data(df: pd.DataFrame, min_rows: int = 1, min_cols: int = 1) -> bool:
    """
    验证Excel数据的有效性
    
    Args:
        df: 要验证的DataFrame
        min_rows: 最小行数要求
        min_cols: 最小列数要求
        
    Returns:
        bool: 数据是否有效
    """
    if df is None or df.empty:
        logger.warning("DataFrame为空")
        return False
    
    if len(df) < min_rows:
        logger.warning(f"数据行数不足，需要至少{min_rows}行，实际{len(df)}行")
        return False
    
    if len(df.columns) < min_cols:
        logger.warning(f"数据列数不足，需要至少{min_cols}列，实际{len(df.columns)}列")
        return False
    
    # 检查是否有数值型数据
    numeric_cols = df.select_dtypes(include=['number']).columns
    if len(numeric_cols) == 0:
        logger.warning("没有找到数值型数据列")
        return False
    
    logger.info(f"数据验证通过，形状: {df.shape}，数值列: {list(numeric_cols)}")
    return True


def create_sample_excel(file_path: Union[str, Path] = "sample_data.xlsx"):
    """
    创建示例Excel文件用于测试
    
    Args:
        file_path: 保存路径
    """
    try:
        file_path = Path(file_path)
        
        # 创建示例数据
        sample_data = {
            '销售数据': pd.DataFrame({
                'Q1': [100, 120, 80, 150],
                'Q2': [150, 130, 90, 180],
                'Q3': [200, 140, 100, 220],
                'Q4': [180, 160, 110, 200]
            }, index=['产品A', '产品B', '产品C', '产品D']),
            
            '学生成绩': pd.DataFrame({
                '数学': [85, 92, 78, 88, 95],
                '英语': [90, 85, 92, 87, 89],
                '物理': [88, 90, 85, 92, 87],
                '化学': [92, 88, 90, 85, 93]
            }, index=['张三', '李四', '王五', '赵六', '钱七']),
            
            '散点数据': pd.DataFrame({
                'X值': [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
                'Y值': [15, 25, 35, 45, 55, 65, 75, 85, 95, 105],
                '大小': [20, 30, 40, 50, 60, 70, 80, 90, 100, 110]
            })
        }
        
        # 保存到Excel文件，确保索引列被正确保存
        with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
            for sheet_name, data in sample_data.items():
                data.to_excel(writer, sheet_name=sheet_name, index=True)
        
        logger.info(f"示例Excel文件已创建: {file_path}")
        return file_path
        
    except Exception as e:
        logger.error(f"创建示例Excel文件时出错: {e}")
        raise
