"""
GraphDrawer Plot Configuration File
Modify your Excel file path and chart settings here
"""

# ==================== Excel File Configuration ====================
# Modify your Excel file path here
EXCEL_FILE_PATH = "sample_data.xlsx"  # Replace with your Excel file path
SHEET_NAME = "销售数据"  # Replace with your sheet name

# ==================== Output Configuration ====================
OUTPUT_DIR = "./my_chart_output"  # Directory to save charts

# ==================== Chart Type Configuration ====================
# Select chart types to generate, can choose multiple
CHART_TYPES = [
    "bar",        # Suitable for categorical data comparison
    "line",       # Suitable for time series data
    "scatter",    # Suitable for two variable relationships
    "heatmap",    # Suitable for matrix data
    "pie"         # Suitable for proportion data
]

# Or choose "all" to generate all charts
# CHART_TYPES = ["all"]

# ==================== Chart Style Configuration ====================
CHART_CONFIG = {
    "figsize": (14, 8),        # (width, height)
    "dpi": 150,                # DPI
    "fontsize": 11,            # Font size
    "font": "SimHei",          # Font name
    "palette": "vibrant_rainbow",  # Palette name
    "grid_alpha": 0.3          # Grid transparency
}

# Available palette options:
# "timeless_professional", "soft_earth", "modern_clarity", "retro_literature", 
# "okabe_ito", "vibrant_rainbow", "cool_blues", "warm_oranges"

# ==================== Chart Title Configuration ====================
CHART_TITLE = "My Data Chart"  # Chart title, leave empty to use sheet name

# ==================== Axis Label Configuration ====================
AXIS_LABEL_CONFIG = {
    "bar": {
        "x_label": "Category",
        "y_label": "Value"
    },
    "line": {
        "x_label": "Category", 
        "y_label": "Value"
    },
    "scatter": {
        "x_label": "X Axis",
        "y_label": "Y Axis",
        "size_column": None,  # Column name for controlling point size, None means not used
        "alpha": 0.7
    },
    "heatmap": {
        "x_label": "Columns",
        "y_label": "Rows",
        "color_map": "viridis"  # Color mapping scheme
    }
}

# ==================== Data Reading Configuration ====================
DATA_READING_CONFIG = {
    "index_col": 0,        # Which column to use as index, 0 means first column, None means no index
    "validate_data": True, # Whether to validate data validity
    "min_rows": 1,         # Minimum row requirement
    "min_cols": 1          # Minimum column requirement
}

# ==================== Advanced Configuration ====================
ADVANCED_CONFIG = {
    "use_gradient": True,          # Whether bar charts use gradient effects
    "show_data_labels": True,      # Whether to show data labels
    "auto_save": True,             # Whether to auto-save charts
    "overwrite_existing": True     # Whether to overwrite existing files
}
