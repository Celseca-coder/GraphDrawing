"""
Plotting script using configuration file
Just modify the parameters in plot_config.py file
"""

import pandas as pd
from pathlib import Path
from typing import List, Optional

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.graph_palette import GraphPalette

# Import configuration
from test_files.plot_config import *

class ConfigPlotter:
    """Configuration-based plotter"""
    
    def __init__(self):
        """Initialize plotter"""
        self.output_dir = Path(OUTPUT_DIR)
        self.output_dir.mkdir(exist_ok=True)
        
        # Set chart configuration
        self.set_chart_config()
        
        print(f"✓ Plotter initialized, output directory: {self.output_dir}")
    
    def set_chart_config(self):
        """Set chart configuration based on config file"""
        # Palette mapping
        palette_mapping = {
            "timeless_professional": GraphPalette.TIMELESS_PROFESSIONAL.value,
            "soft_earth": GraphPalette.SOFT_EARTH.value,
            "modern_clarity": GraphPalette.MODERN_CLARITY.value,
            "retro_literature": GraphPalette.RETRO_LITARATURE.value,
            "okabe_ito": GraphPalette.OKABE_ITO.value,
            "vibrant_rainbow": GraphPalette.VIBRANT_RAINBOW.value,
            "cool_blues": GraphPalette.COOL_BLUES.value,
            "warm_oranges": GraphPalette.WARM_ORANGES.value
        }
        
        colors = palette_mapping.get(CHART_CONFIG["palette"], GraphPalette.VIBRANT_RAINBOW.value)
        
        config = GraphConfig(
            figsize=CHART_CONFIG["figsize"],
            dpi=CHART_CONFIG["dpi"],
            fontsize=CHART_CONFIG["fontsize"],
            font=CHART_CONFIG["font"],
            colors=colors,
            gridalpha=CHART_CONFIG["grid_alpha"]
        )
        
        self.drawer = GraphDrawer(save_dir=self.output_dir, config=config)
        print(f"✓ Chart configuration set: {CHART_CONFIG['palette']} palette, {CHART_CONFIG['figsize']} size")
    
    def view_excel_file(self) -> List[str]:
        """View Excel file sheet names"""
        try:
            sheets = self.drawer.get_excel_sheets(EXCEL_FILE_PATH)
            print(f"✓ Excel file contains sheets: {sheets}")
            return sheets
        except Exception as e:
            print(f"✗ Failed to view Excel file: {e}")
            return []
    
    def load_data(self) -> Optional[pd.DataFrame]:
        """Load Excel data"""
        try:
            data = self.drawer.load_data_from_excel(
                file_path=EXCEL_FILE_PATH,
                sheet_name=SHEET_NAME,
                index_col=DATA_READING_CONFIG["index_col"],
                validate=DATA_READING_CONFIG["validate_data"]
            )
            print(f"✓ Successfully loaded data, shape: {data.shape}")
            print("Data preview:")
            print(data.head())
            return data
        except Exception as e:
            print(f"✗ Failed to load data: {e}")
            return None
    
    def plot_charts(self, data: pd.DataFrame):
        """Plot charts based on configuration"""
        # Determine chart title
        title = CHART_TITLE if CHART_TITLE else SHEET_NAME
        
        # Handle "all" chart types
        if "all" in CHART_TYPES:
            CHART_TYPES[:] = ["bar", "line", "scatter", "heatmap", "pie"]
        
        print(f"\nStarting chart generation, types: {CHART_TYPES}")
        
        for chart_type in CHART_TYPES:
            try:
                if chart_type == "bar":
                    self.plot_bar_chart(data, title)
                elif chart_type == "line":
                    self.plot_line_chart(data, title)
                elif chart_type == "scatter":
                    self.plot_scatter_chart(data, title)
                elif chart_type == "heatmap":
                    self.plot_heatmap(data, title)
                elif chart_type == "pie":
                    self.plot_pie_chart(data, title)
            except Exception as e:
                print(f"✗ Failed to plot {chart_type}: {e}")
    
    def plot_bar_chart(self, data: pd.DataFrame, title: str):
        """Plot bar chart"""
        config = AXIS_LABEL_CONFIG["bar"]
        result = self.drawer.draw_bar_chart(
            data=data,
            title=f"{title} Bar Chart",
            x_name=config["x_label"],
            y_name=config["y_label"],
            use_gradient=ADVANCED_CONFIG["use_gradient"]
        )
        print(f"✓ Bar chart saved: {result}")
    
    def plot_line_chart(self, data: pd.DataFrame, title: str):
        """Plot line chart"""
        config = AXIS_LABEL_CONFIG["line"]
        result = self.drawer.draw_line_chart(
            data=data,
            title=f"{title} Line Chart",
            x_name=config["x_label"],
            y_name=config["y_label"]
        )
        print(f"✓ Line chart saved: {result}")
    
    def plot_scatter_chart(self, data: pd.DataFrame, title: str):
        """Plot scatter chart"""
        config = AXIS_LABEL_CONFIG["scatter"]
        result = self.drawer.draw_scatter_chart(
            data=data,
            title=f"{title} Scatter Chart",
            x_name=config["x_label"],
            y_name=config["y_label"],
            size_column=config["size_column"],
            alpha=config["alpha"]
        )
        print(f"✓ Scatter chart saved: {result}")
    
    def plot_heatmap(self, data: pd.DataFrame, title: str):
        """Plot heatmap"""
        config = AXIS_LABEL_CONFIG["heatmap"]
        result = self.drawer.draw_heatmap(
            data=data,
            title=f"{title} Heatmap",
            x_name=config["x_label"],
            y_name=config["y_label"],
            cmap=config["color_map"]
        )
        print(f"✓ Heatmap saved: {result}")
    
    def plot_pie_chart(self, data: pd.DataFrame, title: str):
        """Plot pie chart"""
        result = self.drawer.draw_pie_chart(data=data)
        print(f"✓ Pie chart saved, {len(result)} files")

def main():
    """Main program"""
    print("=== GraphDrawer Configuration File Plotting Tool ===")
    print("Using settings from configuration file...\n")
    
    # Create plotter
    plotter = ConfigPlotter()
    
    # View Excel file
    print(f"Excel file path: {EXCEL_FILE_PATH}")
    sheets = plotter.view_excel_file()
    
    if not sheets:
        print("Cannot read Excel file, please check file path")
        return
    
    # Check if sheet exists
    if SHEET_NAME not in sheets:
        print(f"Sheet '{SHEET_NAME}' does not exist, available sheets: {sheets}")
        return
    
    # Load data
    print(f"\nLoading sheet: {SHEET_NAME}")
    data = plotter.load_data()
    
    if data is None:
        print("Cannot load data, program ends")
        return
    
    # Plot charts
    plotter.plot_charts(data)
    
    print(f"\n✓ All charts generated successfully!")
    print(f"Output directory: {plotter.output_dir}")

if __name__ == "__main__":
    main()
