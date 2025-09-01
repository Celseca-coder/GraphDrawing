"""
GraphDrawer 自定义绘图脚本
允许用户指定Excel文件路径和选择图表类型
"""

import pandas as pd
from pathlib import Path
from typing import List, Optional

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.graph_palette import GraphPalette

class 自定义绘图器:
    """自定义绘图器类，支持灵活配置"""
    
    def __init__(self, 输出目录: str = "./自定义输出"):
        """
        初始化自定义绘图器
        
        Args:
            输出目录: 图表保存目录
        """
        self.输出目录 = Path(输出目录)
        self.输出目录.mkdir(exist_ok=True)
        self.drawer = GraphDrawer(save_dir=self.输出目录)
    
    def 设置自定义配置(self, 
                    图表尺寸: tuple = (14, 8),
                    分辨率: int = 150,
                    字体大小: int = 11,
                    字体: str = "SimHei",
                    调色板: str = "活力彩虹",
                    网格透明度: float = 0.3):
        """
        设置自定义配置
        
        Args:
            图表尺寸: 图表尺寸 (宽度, 高度)
            分辨率: 图表分辨率
            字体大小: 字体大小
            字体: 字体名称
            调色板: 调色板名称
            网格透明度: 网格透明度
        """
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
        
        colors = 调色板映射.get(调色板, GraphPalette.VIBRANT_RAINBOW.value)
        
        config = GraphConfig(
            figsize=图表尺寸,
            dpi=分辨率,
            fontsize=字体大小,
            font=字体,
            colors=colors,
            gridalpha=网格透明度
        )
        
        self.drawer = GraphDrawer(save_dir=self.输出目录, config=config)
        print(f"✓ 已设置自定义配置：{调色板}调色板，{图表尺寸}尺寸，{分辨率}DPI")
    
    def 查看Excel工作表(self, excel文件路径: str) -> List[str]:
        """
        查看Excel文件包含的工作表
        
        Args:
            excel文件路径: Excel文件路径
            
        Returns:
            工作表名称列表
        """
        try:
            sheets = self.drawer.get_excel_sheets(excel文件路径)
            print(f"✓ Excel文件包含工作表: {sheets}")
            return sheets
        except Exception as e:
            print(f"✗ 查看工作表失败: {e}")
            return []
    
    def 读取Excel数据(self, 
                    excel文件路径: str,
                    工作表名称: str,
                    索引列: int = 0,
                    验证数据: bool = True) -> Optional[pd.DataFrame]:
        """
        读取Excel数据
        
        Args:
            excel文件路径: Excel文件路径
            工作表名称: 工作表名称
            索引列: 索引列位置
            验证数据: 是否验证数据
            
        Returns:
            读取的数据
        """
        try:
            data = self.drawer.load_data_from_excel(
                file_path=excel文件路径,
                sheet_name=工作表名称,
                index_col=索引列,
                validate=验证数据
            )
            print(f"✓ 成功读取数据，形状: {data.shape}")
            print("数据预览:")
            print(data.head())
            return data
        except Exception as e:
            print(f"✗ 读取数据失败: {e}")
            return None
    
    def 绘制柱状图(self, 
                 数据: pd.DataFrame,
                 标题: str = "柱状图",
                 x轴标签: str = "类别",
                 y轴标签: str = "数值",
                 使用渐变: bool = True) -> bool:
        """绘制柱状图"""
        try:
            result = self.drawer.draw_bar_chart(
                data=数据,
                title=标题,
                x_name=x轴标签,
                y_name=y轴标签,
                use_gradient=使用渐变
            )
            print(f"✓ 柱状图已保存: {result}")
            return True
        except Exception as e:
            print(f"✗ 绘制柱状图失败: {e}")
            return False
    
    def 绘制折线图(self, 
                 数据: pd.DataFrame,
                 标题: str = "折线图",
                 x轴标签: str = "类别",
                 y轴标签: str = "数值") -> bool:
        """绘制折线图"""
        try:
            result = self.drawer.draw_line_chart(
                data=数据,
                title=标题,
                x_name=x轴标签,
                y_name=y轴标签
            )
            print(f"✓ 折线图已保存: {result}")
            return True
        except Exception as e:
            print(f"✗ 绘制折线图失败: {e}")
            return False
    
    def 绘制散点图(self, 
                 数据: pd.DataFrame,
                 标题: str = "散点图",
                 x轴标签: str = "X轴",
                 y轴标签: str = "Y轴",
                 大小列: Optional[str] = None,
                 透明度: float = 0.7) -> bool:
        """绘制散点图"""
        try:
            result = self.drawer.draw_scatter_chart(
                data=数据,
                title=标题,
                x_name=x轴标签,
                y_name=y轴标签,
                size_column=大小列,
                alpha=透明度
            )
            print(f"✓ 散点图已保存: {result}")
            return True
        except Exception as e:
            print(f"✗ 绘制散点图失败: {e}")
            return False
    
    def 绘制热力图(self, 
                 数据: pd.DataFrame,
                 标题: str = "热力图",
                 x轴标签: str = "列",
                 y轴标签: str = "行",
                 颜色映射: str = "viridis") -> bool:
        """绘制热力图"""
        try:
            result = self.drawer.draw_heatmap(
                data=数据,
                title=标题,
                x_name=x轴标签,
                y_name=y轴标签,
                cmap=颜色映射
            )
            print(f"✓ 热力图已保存: {result}")
            return True
        except Exception as e:
            print(f"✗ 绘制热力图失败: {e}")
            return False
    
    def 绘制饼图(self, 数据: pd.DataFrame) -> bool:
        """绘制饼图"""
        try:
            result = self.drawer.draw_pie_chart(data=数据)
            print(f"✓ 饼图已保存，共 {len(result)} 个文件")
            return True
        except Exception as e:
            print(f"✗ 绘制饼图失败: {e}")
            return False

def 主程序():
    """主程序 - 用户交互界面"""
    print("=== GraphDrawer 自定义绘图工具 ===")
    print("支持指定Excel文件路径和选择图表类型\n")
    
    # 1. 创建绘图器
    绘图器 = 自定义绘图器(输出目录="./我的自定义图表")
    
    # 2. 获取用户输入
    print("请输入以下信息：")
    
    # Excel文件路径
    excel文件路径 = input("Excel文件路径 (例如: C:/数据/销售数据.xlsx): ").strip()
    if not excel文件路径:
        print("使用默认示例文件: sample_data.xlsx")
        excel文件路径 = "sample_data.xlsx"
    
    # 查看工作表
    print(f"\n正在查看Excel文件: {excel文件路径}")
    工作表列表 = 绘图器.查看Excel工作表(excel文件路径)
    
    if not 工作表列表:
        print("无法读取Excel文件，请检查文件路径")
        return
    
    # 选择工作表
    print(f"\n可用工作表: {工作表列表}")
    工作表名称 = input(f"请选择工作表 (默认: {工作表列表[0]}): ").strip()
    if not 工作表名称:
        工作表名称 = 工作表列表[0]
    
    # 自定义配置
    print("\n=== 自定义配置 ===")
    是否自定义配置 = input("是否使用自定义配置? (y/n, 默认: n): ").strip().lower()
    
    if 是否自定义配置 == 'y':
        调色板 = input("选择调色板 (经典稳重/活力彩虹/清凉蓝调/温暖橙调, 默认: 活力彩虹): ").strip()
        if not 调色板:
            调色板 = "活力彩虹"
        
        图表尺寸输入 = input("图表尺寸 (宽度,高度, 默认: 14,8): ").strip()
        if 图表尺寸输入:
            图表尺寸 = tuple(map(int, 图表尺寸输入.split(',')))
        else:
            图表尺寸 = (14, 8)
        
        绘图器.设置自定义配置(调色板=调色板, 图表尺寸=图表尺寸)
    
    # 读取数据
    print(f"\n正在读取数据: {工作表名称}")
    数据 = 绘图器.读取Excel数据(excel文件路径, 工作表名称)
    
    if 数据 is None:
        print("无法读取数据，程序结束")
        return
    
    # 选择图表类型
    print("\n=== 选择图表类型 ===")
    print("可用的图表类型:")
    print("1. 柱状图 - 适合分类数据对比")
    print("2. 折线图 - 适合时间序列数据")
    print("3. 散点图 - 适合两个变量关系")
    print("4. 热力图 - 适合矩阵数据")
    print("5. 饼图 - 适合比例数据")
    print("6. 全部图表 - 生成所有类型的图表")
    
    图表选择 = input("请选择图表类型 (1-6, 默认: 6): ").strip()
    if not 图表选择:
        图表选择 = "6"
    
    # 获取图表标题
    图表标题 = input("图表标题 (默认使用工作表名称): ").strip()
    if not 图表标题:
        图表标题 = 工作表名称
    
    # 绘制图表
    print(f"\n正在生成图表...")
    
    if 图表选择 == "1" or 图表选择 == "6":
        绘图器.绘制柱状图(数据, f"{图表标题}柱状图")
    
    if 图表选择 == "2" or 图表选择 == "6":
        绘图器.绘制折线图(数据, f"{图表标题}折线图")
    
    if 图表选择 == "3" or 图表选择 == "6":
        绘图器.绘制散点图(数据, f"{图表标题}散点图")
    
    if 图表选择 == "4" or 图表选择 == "6":
        绘图器.绘制热力图(数据, f"{图表标题}热力图")
    
    if 图表选择 == "5" or 图表选择 == "6":
        绘图器.绘制饼图(数据)
    
    print(f"\n✓ 图表生成完成！请查看目录: {绘图器.输出目录}")

def 快速绘图(excel文件路径: str, 工作表名称: str, 图表类型: str = "全部", 输出目录: str = "./快速输出"):
    """
    快速绘图函数 - 无需用户交互
    
    Args:
        excel文件路径: Excel文件路径
        工作表名称: 工作表名称
        图表类型: 图表类型 ("柱状图", "折线图", "散点图", "热力图", "饼图", "全部")
        输出目录: 输出目录
    """
    print(f"=== 快速绘图: {excel文件路径} - {工作表名称} ===")
    
    # 创建绘图器
    绘图器 = 自定义绘图器(输出目录=输出目录)
    
    # 设置默认配置
    绘图器.设置自定义配置(调色板="活力彩虹", 图表尺寸=(14, 8))
    
    # 读取数据
    数据 = 绘图器.读取Excel数据(excel文件路径, 工作表名称)
    if 数据 is None:
        return
    
    # 绘制图表
    if 图表类型 in ["柱状图", "全部"]:
        绘图器.绘制柱状图(数据, f"{工作表名称}柱状图")
    
    if 图表类型 in ["折线图", "全部"]:
        绘图器.绘制折线图(数据, f"{工作表名称}折线图")
    
    if 图表类型 in ["散点图", "全部"]:
        绘图器.绘制散点图(数据, f"{工作表名称}散点图")
    
    if 图表类型 in ["热力图", "全部"]:
        绘图器.绘制热力图(数据, f"{工作表名称}热力图")
    
    if 图表类型 in ["饼图", "全部"]:
        绘图器.绘制饼图(数据)
    
    print(f"✓ 快速绘图完成！输出目录: {输出目录}")

if __name__ == "__main__":
    # 方式1: 交互式绘图
    主程序()
    
    # 方式2: 快速绘图 (取消注释下面的代码来使用)
    # 快速绘图(
    #     excel文件路径="sample_data.xlsx",
    #     工作表名称="销售数据",
    #     图表类型="全部",
    #     输出目录="./快速输出"
    # )
