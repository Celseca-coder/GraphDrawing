# GraphDrawer: 专业图表绘制工具

一个功能强大的Python图表绘制工具，支持多种图表类型和丰富的自定义选项。
## 使用方式

### 基本使用
1. 运行custom_plot_script.py
2. 根据提示操作

## 功能特性

### 数据输入方式
- **DataFrame** - 直接传入pandas DataFrame
- **Excel文件** - 支持.xlsx和.xls格式，可指定工作表、列、行等

### 支持的图表类型
- **柱状图** - 支持分组、渐变效果、数据标签
- **折线图** - 支持多线、不同标记样式、数据标签  
- **饼图** - 支持多行数据生成多个饼图
- **散点图** - 支持大小映射、渐变效果、数据标签
- **热力图** - 支持自定义颜色映射、数值标注

### 颜色调色板
- 经典稳重 (Timeless Professional)
- 柔和大地 (Soft Earth)
- 现代清新 (Modern Clarity)
- 复古人文 (Retro Literature)
- Okabe-Ito
- 活力彩虹 (Vibrant Rainbow)
- 清凉蓝调 (Cool Blues)
- 温暖橙调 (Warm Oranges)

### 自定义配置
- 图表尺寸和分辨率
- 字体和字号
- 网格和边框透明度
- 线条宽度和标记大小
- 散点图大小和透明度
- 热力图颜色映射


## 代码结构
#### 从DataFrame绘制图表
```python
from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
import pandas as pd

# 创建配置和绘图器
config = GraphConfig()
drawer = GraphDrawer(save_dir="./output", config=config)

# 准备数据
data = pd.DataFrame(...)

# 绘制图表
drawer.draw_bar_chart(data, title="我的柱状图")
drawer.draw_line_chart(data, title="我的折线图")
drawer.draw_scatter_chart(data, title="我的散点图")
drawer.draw_heatmap(data, title="我的热力图")
```

#### 从Excel文件绘制图表
```python
from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig

# 创建绘图器
drawer = GraphDrawer(save_dir="./output")

# 从Excel文件加载数据
data = drawer.load_data_from_excel(
    file_path="data.xlsx",
    sheet_name="销售数据"
)

# 绘制图表
drawer.draw_bar_chart(data, title="销售数据柱状图")

# 获取Excel文件中的所有工作表
sheets = drawer.get_excel_sheets("data.xlsx")
print(f"工作表: {sheets}")
```

### 自定义配置
```python
from src.graph_palette import GraphPalette

# 自定义配置
config = GraphConfig(
    figsize=(16, 10),
    dpi=150,
    colors=GraphPalette.VIBRANT_RAINBOW.value,
    fontsize=12
)
```

## 文件结构
- `src/graph_config.py` - 图表配置类
- `src/graph_drawer.py` - 主要绘图类
- `src/graph_palette.py` - 颜色调色板
- `src/plots/` - 各种图表类型的实现
- `src/utils/` - 工具函数
  - `excel_utils.py` - Excel文件读取工具
  - `plot_utils.py` - 绘图工具函数
  - `color_utils.py` - 颜色处理工具
  - `data_utils.py` - 数据处理工具