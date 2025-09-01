import logging
from pathlib import Path
from typing import Optional, List, Union

import pandas as pd

from src.graph_config import GraphConfig
from src.plots.bars import plot_bar
from src.plots.lines import plot_multiline_chart
from src.plots.pie import plot_pie_chart
from src.plots.scatter import plot_scatter
from src.plots.heatmap import plot_heatmap
from src.utils.excel_utils import read_excel_data, get_excel_sheet_names, validate_excel_data

logger = logging.getLogger(__name__)


class GraphDrawer:
    """用于提供绘图的类"""
    
    def __init__(
        self,
        save_dir: Path,
        config: Optional[GraphConfig] = None
    ):
        """
        初始化 GraphDrawer 实例
        
        Args:
            save_dir: 保存文件夹路径
            config: 绘图配置对象，如果未提供则使用默认配置
        """
        self.save_dir = save_dir
        self.config = config or GraphConfig()
    
    def load_data_from_excel(
        self,
        file_path: Union[str, Path],
        sheet_name: Optional[Union[str, int]] = 0,
        header: Optional[Union[int, list]] = 0,
        index_col: Optional[Union[int, str, list]] = None,
        usecols: Optional[Union[str, list, int]] = None,
        skiprows: Optional[Union[int, list]] = None,
        nrows: Optional[int] = None,
        validate: bool = True,
        min_rows: int = 1,
        min_cols: int = 1,
    ) -> pd.DataFrame:
        """
        从Excel文件加载数据
        
        Args:
            file_path: Excel文件路径
            sheet_name: 工作表名称或索引，默认为0（第一个工作表）
            header: 表头行索引，默认为0（第一行作为表头）
            index_col: 索引列，默认为None
            usecols: 要读取的列，默认为None（读取所有列）
            skiprows: 要跳过的行数，默认为None
            nrows: 要读取的行数，默认为None（读取所有行）
            validate: 是否验证数据有效性
            min_rows: 最小行数要求
            min_cols: 最小列数要求
            
        Returns:
            pd.DataFrame: 加载的数据
            
        Raises:
            FileNotFoundError: 文件不存在时
            ValueError: 数据验证失败时
            Exception: 其他读取错误时
        """
        try:
            # 读取Excel数据
            df = read_excel_data(
                file_path=file_path,
                sheet_name=sheet_name,
                header=header,
                index_col=index_col,
                usecols=usecols,
                skiprows=skiprows,
                nrows=nrows
            )
            
            # 验证数据
            if validate and not validate_excel_data(df, min_rows, min_cols):
                raise ValueError("Excel数据验证失败")
            
            logger.info(f"成功从Excel文件加载数据: {file_path}")
            return df
            
        except Exception as e:
            logger.error(f"从Excel文件加载数据时出错: {e}")
            raise
    
    def get_excel_sheets(self, file_path: Union[str, Path]) -> list:
        """
        获取Excel文件中的所有工作表名称
        
        Args:
            file_path: Excel文件路径
            
        Returns:
            list: 工作表名称列表
        """
        try:
            return get_excel_sheet_names(file_path)
        except Exception as e:
            logger.error(f"获取Excel工作表名称时出错: {e}")
            raise
    
    def draw_bar_chart(
        self,
        data: Union[pd.DataFrame, pd.Series],
        title: Optional[str] = None,
        x_name: Optional[str] = None,
        y_name: Optional[str] = None,
        copy: bool = True,
        need_scale: bool = False,
        use_gradient: bool = False,
    ) -> Optional[Path]:
        """
        绘制柱状图
        
        Args:
            data: 用于绘图的数据
            title: 图表标题
            x_name: x轴名称
            y_name: y轴名称
            copy: 是否允许复制数据
            need_scale: 是否需要缩放数据
            use_gradient: 是否使用渐变效果
            
        Returns:
            图表保存路径，如果保存失败则返回None
        """
        try:
            save_path = plot_bar(
                ori_df=data,
                graph_args=self.config,
                save_dir=self.save_dir,
                title=title,
                x_name=x_name,
                y_name=y_name,
                copy=copy,
                need_scale=need_scale,
                use_grediant=use_gradient,
            )
            return save_path
        except Exception as e:
            logger.error(f"绘制柱状图时出错: {e}")
            return None
    
    def draw_line_chart(
        self,
        data: pd.DataFrame,
        title: Optional[str] = None,
        x_name: Optional[str] = None,
        y_name: Optional[str] = None,
        copy: bool = True,
        need_scale: bool = False,
        use_gradient: bool = False,
    ) -> Optional[Path]:
        """
        绘制折线图
        
        Args:
            data: 用于绘图的数据
            title: 图表标题
            x_name: x轴名称
            y_name: y轴名称
            copy: 是否允许复制数据
            need_scale: 是否需要缩放数据
            use_gradient: 是否使用渐变效果
            
        Returns:
            图表保存路径，如果保存失败则返回None
        """
        try:
            save_path = plot_multiline_chart(
                df=data,
                graph_args=self.config,
                save_dir=self.save_dir,
                title=title,
                x_name=x_name,
                y_name=y_name,
                copy=copy,
                need_scale=need_scale,
                use_gradient=use_gradient,
            )
            return save_path
        except Exception as e:
            logger.error(f"绘制折线图时出错: {e}")
            return None
    
    def draw_pie_chart(
        self,
        data: pd.DataFrame,
    ) -> Optional[List[Path]]:
        """
        绘制饼图
        
        Args:
            data: 用于绘图的数据
            
        Returns:
            图表保存路径列表，如果保存失败则返回None
        """
        try:
            save_paths = plot_pie_chart(
                df=data,
                graph_args=self.config,
                save_dir=self.save_dir,
            )
            return save_paths
        except Exception as e:
            logger.error(f"绘制饼图时出错: {e}")
            return None
    
    def draw_scatter_chart(
        self,
        data: pd.DataFrame,
        title: Optional[str] = None,
        x_name: Optional[str] = None,
        y_name: Optional[str] = None,
        copy: bool = True,
        need_scale: bool = False,
        use_gradient: bool = False,
        size_column: Optional[str] = None,
        alpha: float = 0.7,
    ) -> Optional[Path]:
        """
        绘制散点图
        
        Args:
            data: 用于绘图的数据，需要至少两列
            title: 图表标题
            x_name: x轴名称
            y_name: y轴名称
            copy: 是否允许复制数据
            need_scale: 是否需要缩放数据
            use_gradient: 是否使用渐变效果
            size_column: 用于控制点大小的列名
            alpha: 透明度
            
        Returns:
            图表保存路径，如果保存失败则返回None
        """
        try:
            save_path = plot_scatter(
                df=data,
                graph_args=self.config,
                save_dir=self.save_dir,
                title=title,
                x_name=x_name,
                y_name=y_name,
                copy=copy,
                need_scale=need_scale,
                use_gradient=use_gradient,
                size_column=size_column,
                alpha=alpha,
            )
            return save_path
        except Exception as e:
            logger.error(f"绘制散点图时出错: {e}")
            return None
    
    def draw_heatmap(
        self,
        data: pd.DataFrame,
        title: Optional[str] = None,
        x_name: Optional[str] = None,
        y_name: Optional[str] = None,
        copy: bool = True,
        need_scale: bool = False,
        cmap: str = "custom",  # 默认使用自定义颜色映射
        annot: bool = True,
        fmt: str = ".2f",
        cbar: bool = True,
    ) -> Optional[Path]:
        """
        绘制热力图
        
        Args:
            data: 用于绘图的数据
            title: 图表标题
            x_name: x轴名称
            y_name: y轴名称
            copy: 是否允许复制数据
            need_scale: 是否需要缩放数据
            cmap: 颜色映射
            annot: 是否显示数值标注
            fmt: 数值格式
            cbar: 是否显示颜色条
            
        Returns:
            图表保存路径，如果保存失败则返回None
        """
        try:
            save_path = plot_heatmap(
                df=data,
                graph_args=self.config,
                save_dir=self.save_dir,
                title=title,
                x_name=x_name,
                y_name=y_name,
                copy=copy,
                need_scale=need_scale,
                cmap=cmap,
                annot=annot,
                fmt=fmt,
                cbar=cbar,
            )
            return save_path
        except Exception as e:
            logger.error(f"绘制热力图时出错: {e}")
            return None
