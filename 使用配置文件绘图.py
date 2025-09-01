"""
使用配置文件进行绘图的脚本
只需要修改 绘图配置.py 文件中的参数即可
"""

import pandas as pd
from pathlib import Path
from typing import List, Optional

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.graph_palette import GraphPalette

# 导入配置文件
from 绘图配置 import *

class 配置绘图器:
    """基于配置文件的绘图器"""
    
    def __init__(self):
        """初始化绘图器"""
        self.输出目录 = Path(输出目录)
        self.输出目录.mkdir(exist_ok=True)
        
        # 设置图表配置
        self.设置图表配置()
        
        print(f"✓ 绘图器初始化完成，输出目录: {self.输出目录}")
    
    def 设置图表配置(self):
        """根据配置文件设置图表配置"""
        # 调色板映射
        调色板映射 = {
            "经典稳重": GraphPalette.TIMELESS_PROFESSIONAL.value,
            "柔和大地": GraphPalette.SOFT_EARTH.value,
            "现代清新": GraphPalette.MODERN_CLARITY.value,
            "复古人文": GraphPalette.RETRO_LITARATURE.value,
            "Okabe-Ito": GraphPalette.OKABE_ITO.value,
            "活力彩虹": GraphPalette.VIBRANT_RAINBOW.value,
            "清凉蓝调": GraphPalette.COOL_BLUES.value,
            "温暖橙调": GraphPalette.WARM_ORANGES.value
        }
        
        colors = 调色板映射.get(图表配置["调色板"], GraphPalette.VIBRANT_RAINBOW.value)
        
        config = GraphConfig(
            figsize=图表配置["图表尺寸"],
            dpi=图表配置["分辨率"],
            fontsize=图表配置["字体大小"],
            font=图表配置["字体"],
            colors=colors,
            gridalpha=图表配置["网格透明度"]
        )
        
        self.drawer = GraphDrawer(save_dir=self.输出目录, config=config)
        print(f"✓ 已设置图表配置：{图表配置['调色板']}调色板，{图表配置['图表尺寸']}尺寸")
    
    def 查看Excel文件(self) -> List[str]:
        """查看Excel文件包含的工作表"""
        try:
            sheets = self.drawer.get_excel_sheets(EXCEL文件路径)
            print(f"✓ Excel文件包含工作表: {sheets}")
            return sheets
        except Exception as e:
            print(f"✗ 查看Excel文件失败: {e}")
            return []
    
    def 读取数据(self) -> Optional[pd.DataFrame]:
        """读取Excel数据"""
        try:
            data = self.drawer.load_data_from_excel(
                file_path=EXCEL文件路径,
                sheet_name=工作表名称,
                index_col=数据读取配置["索引列"],
                validate=数据读取配置["验证数据"]
            )
            print(f"✓ 成功读取数据，形状: {data.shape}")
            print("数据预览:")
            print(data.head())
            return data
        except Exception as e:
            print(f"✗ 读取数据失败: {e}")
            return None
    
    def 绘制图表(self, 数据: pd.DataFrame):
        """根据配置绘制图表"""
        # 确定图表标题
        标题 = 图表标题 if 图表标题 else 工作表名称
        
        # 处理"全部"图表类型
        if "全部" in 生成图表类型:
            生成图表类型[:] = ["柱状图", "折线图", "散点图", "热力图", "饼图"]
        
        print(f"\n开始生成图表，类型: {生成图表类型}")
        
        for 图表类型 in 生成图表类型:
            try:
                if 图表类型 == "柱状图":
                    self.绘制柱状图(数据, 标题)
                elif 图表类型 == "折线图":
                    self.绘制折线图(数据, 标题)
                elif 图表类型 == "散点图":
                    self.绘制散点图(数据, 标题)
                elif 图表类型 == "热力图":
                    self.绘制热力图(数据, 标题)
                elif 图表类型 == "饼图":
                    self.绘制饼图(数据, 标题)
            except Exception as e:
                print(f"✗ 绘制{图表类型}失败: {e}")
    
    def 绘制柱状图(self, 数据: pd.DataFrame, 标题: str):
        """绘制柱状图"""
        config = 轴标签配置["柱状图"]
        result = self.drawer.draw_bar_chart(
            data=数据,
            title=f"{标题}柱状图",
            x_name=config["x轴标签"],
            y_name=config["y轴标签"],
            use_gradient=高级配置["使用渐变"]
        )
        print(f"✓ 柱状图已保存: {result}")
    
    def 绘制折线图(self, 数据: pd.DataFrame, 标题: str):
        """绘制折线图"""
        config = 轴标签配置["折线图"]
        result = self.drawer.draw_line_chart(
            data=数据,
            title=f"{标题}折线图",
            x_name=config["x轴标签"],
            y_name=config["y轴标签"]
        )
        print(f"✓ 折线图已保存: {result}")
    
    def 绘制散点图(self, 数据: pd.DataFrame, 标题: str):
        """绘制散点图"""
        config = 轴标签配置["散点图"]
        result = self.drawer.draw_scatter_chart(
            data=数据,
            title=f"{标题}散点图",
            x_name=config["x轴标签"],
            y_name=config["y轴标签"],
            size_column=config["大小列"],
            alpha=config["透明度"]
        )
        print(f"✓ 散点图已保存: {result}")
    
    def 绘制热力图(self, 数据: pd.DataFrame, 标题: str):
        """绘制热力图"""
        config = 轴标签配置["热力图"]
        result = self.drawer.draw_heatmap(
            data=数据,
            title=f"{标题}热力图",
            x_name=config["x轴标签"],
            y_name=config["y轴标签"],
            cmap=config["颜色映射"]
        )
        print(f"✓ 热力图已保存: {result}")
    
    def 绘制饼图(self, 数据: pd.DataFrame, 标题: str):
        """绘制饼图"""
        result = self.drawer.draw_pie_chart(data=数据)
        print(f"✓ 饼图已保存，共 {len(result)} 个文件")

def 主程序():
    """主程序"""
    print("=== GraphDrawer 配置文件绘图工具 ===")
    print("正在使用配置文件中的设置...\n")
    
    # 创建绘图器
    绘图器 = 配置绘图器()
    
    # 查看Excel文件
    print(f"Excel文件路径: {EXCEL文件路径}")
    sheets = 绘图器.查看Excel文件()
    
    if not sheets:
        print("无法读取Excel文件，请检查文件路径")
        return
    
    # 检查工作表是否存在
    if 工作表名称 not in sheets:
        print(f"工作表 '{工作表名称}' 不存在，可用工作表: {sheets}")
        return
    
    # 读取数据
    print(f"\n正在读取工作表: {工作表名称}")
    数据 = 绘图器.读取数据()
    
    if 数据 is None:
        print("无法读取数据，程序结束")
        return
    
    # 绘制图表
    绘图器.绘制图表(数据)
    
    print(f"\n✓ 所有图表生成完成！")
    print(f"输出目录: {绘图器.输出目录}")

if __name__ == "__main__":
    主程序()
