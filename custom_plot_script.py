"""
GraphDrawer Custom Plotting Script
Allows users to specify Excel file paths and select chart types
"""

import pandas as pd
from pathlib import Path
from typing import List, Optional

from src.graph_drawer import GraphDrawer
from src.graph_config import GraphConfig
from src.graph_palette import GraphPalette

class CustomPlotter:
    """Custom plotter class with flexible configuration"""
    
    def __init__(self, output_dir: str = "./custom_output"):
        """
        Initialize custom plotter
        
        Args:
            output_dir: Directory to save charts
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.drawer = GraphDrawer(save_dir=self.output_dir)
    
    def set_custom_config(self, 
                         figsize: tuple = (14, 8),
                         dpi: int = 150,
                         fontsize: int = 11,
                         font: str = "SimHei",
                         palette: str = "vibrant_rainbow",
                         grid_alpha: float = 0.3):
        """
        Set custom configuration
        
        Args:
            figsize: Figure size (width, height)
            dpi: Figure resolution
            fontsize: Font size
            font: Font name
            palette: Palette name
            grid_alpha: Grid transparency
        """
        # Palette mapping
        palette_mapping = {
            "timeless_professional": GraphPalette.TIMELESS_PROFESSIONAL.value,
            "soft_earth": GraphPalette.SOFT_EARTH.value,
            "modern_clarity": GraphPalette.MODERN_CLARITY.value,
            "retro_literature": GraphPalette.RETRO_LITARATURE.value,
            "okabe_ito": GraphPalette.OKABE_ITO.value,
            "vibrant_rainbow": GraphPalette.VIBRANT_RAINBOW.value,
            "cool_blues": GraphPalette.COOL_BLUES.value,
            "warm_oranges": GraphPalette.WARM_ORANGES.value  # Updated with new colors
        }
        
        colors = palette_mapping.get(palette, GraphPalette.VIBRANT_RAINBOW.value)
        
        config = GraphConfig(
            figsize=figsize,
            dpi=dpi,
            fontsize=fontsize,
            font=font,
            colors=colors,
            gridalpha=grid_alpha
        )
        
        self.drawer = GraphDrawer(save_dir=self.output_dir, config=config)
        print(f"✓ Custom configuration set: {palette} palette, {figsize} size, {dpi} DPI")
    
    def get_excel_sheets(self, excel_file_path: str) -> List[str]:
        """
        Get Excel file sheet names
        
        Args:
            excel_file_path: Excel file path
            
        Returns:
            List of sheet names
        """
        try:
            sheets = self.drawer.get_excel_sheets(excel_file_path)
            print(f"✓ Excel file contains sheets: {sheets}")
            return sheets
        except Exception as e:
            print(f"✗ Failed to get sheets: {e}")
            return []
    
    def load_excel_data(self, 
                       excel_file_path: str,
                       sheet_name: str,
                       index_col: int = 0,
                       validate_data: bool = True) -> Optional[pd.DataFrame]:
        """
        Load Excel data
        
        Args:
            excel_file_path: Excel file path
            sheet_name: Sheet name
            index_col: Index column position
            validate_data: Whether to validate data
            
        Returns:
            Loaded data
        """
        try:
            data = self.drawer.load_data_from_excel(
                file_path=excel_file_path,
                sheet_name=sheet_name,
                index_col=index_col,
                validate=validate_data
            )
            print(f"✓ Successfully loaded data, shape: {data.shape}")
            print("Data preview:")
            print(data.head())
            return data
        except Exception as e:
            print(f"✗ Failed to load data: {e}")
            return None
    
    def plot_bar_chart(self, 
                      data: pd.DataFrame,
                      title: str = "Bar Chart",
                      x_label: str = "Category",
                      y_label: str = "Value",
                      use_gradient: bool = True) -> bool:
        """Plot bar chart"""
        try:
            result = self.drawer.draw_bar_chart(
                data=data,
                title=title,
                x_name=x_label,
                y_name=y_label,
                use_gradient=use_gradient
            )
            print(f"✓ Bar chart saved: {result}")
            return True
        except Exception as e:
            print(f"✗ Failed to plot bar chart: {e}")
            return False
    
    def plot_line_chart(self, 
                       data: pd.DataFrame,
                       title: str = "Line Chart",
                       x_label: str = "Category",
                       y_label: str = "Value") -> bool:
        """Plot line chart"""
        try:
            result = self.drawer.draw_line_chart(
                data=data,
                title=title,
                x_name=x_label,
                y_name=y_label
            )
            print(f"✓ Line chart saved: {result}")
            return True
        except Exception as e:
            print(f"✗ Failed to plot line chart: {e}")
            return False
    
    def plot_scatter_chart(self, 
                          data: pd.DataFrame,
                          title: str = "Scatter Chart",
                          x_label: str = "X Axis",
                          y_label: str = "Y Axis",
                          size_column: Optional[str] = None,
                          alpha: float = 0.7) -> bool:
        """Plot scatter chart"""
        try:
            result = self.drawer.draw_scatter_chart(
                data=data,
                title=title,
                x_name=x_label,
                y_name=y_label,
                size_column=size_column,
                alpha=alpha
            )
            print(f"✓ Scatter chart saved: {result}")
            return True
        except Exception as e:
            print(f"✗ Failed to plot scatter chart: {e}")
            return False
    
    def plot_heatmap(self, 
                    data: pd.DataFrame,
                    title: str = "Heatmap",
                    x_label: str = "Columns",
                    y_label: str = "Rows",
                    color_map: str = "viridis") -> bool:
        """Plot heatmap"""
        try:
            result = self.drawer.draw_heatmap(
                data=data,
                title=title,
                x_name=x_label,
                y_name=y_label,
                cmap=color_map
            )
            print(f"✓ Heatmap saved: {result}")
            return True
        except Exception as e:
            print(f"✗ Failed to plot heatmap: {e}")
            return False
    
    def plot_pie_chart(self, data: pd.DataFrame) -> bool:
        """Plot pie chart"""
        try:
            result = self.drawer.draw_pie_chart(data=data)
            print(f"✓ Pie chart saved, {len(result)} files")
            return True
        except Exception as e:
            print(f"✗ Failed to plot pie chart: {e}")
            return False

def main_program():
    """Main program - user interactive interface"""
    print("=== GraphDrawer Custom Plotting Tool ===")
    print("Supports specifying Excel file paths and selecting chart types\n")
    
    # 1. Create plotter
    plotter = CustomPlotter(output_dir="./my_custom_charts")
    
    # 2. Get user input
    print("Please enter the following information:")
    
    # Excel file path
    excel_file_path = input("Excel file path (e.g., C:/data/sales_data.xlsx): ").strip()
    if not excel_file_path:
        print("Using default example file: sample_data.xlsx")
        excel_file_path = "sample_data.xlsx"
    
    # View sheets
    print(f"\nViewing Excel file: {excel_file_path}")
    sheet_list = plotter.get_excel_sheets(excel_file_path)
    
    if not sheet_list:
        print("Cannot read Excel file, please check file path")
        return
    
    # Select sheet
    print(f"\nAvailable sheets: {sheet_list}")
    sheet_name = input(f"Please select sheet (default: {sheet_list[0]}): ").strip()
    if not sheet_name:
        sheet_name = sheet_list[0]
    
    # Custom configuration
    print("\n=== Custom Configuration ===")
    use_custom_config = input("Use custom configuration? (y/n, default: n): ").strip().lower()
    
    if use_custom_config == 'y':
        palette = input("Select palette (timeless_professional/vibrant_rainbow/cool_blues/warm_oranges, default: vibrant_rainbow): ").strip()
        if not palette:
            palette = "vibrant_rainbow"
        
        figsize_input = input("Figure size (width,height, default: 14,8): ").strip()
        if figsize_input:
            figsize = tuple(map(int, figsize_input.split(',')))
        else:
            figsize = (14, 8)
        
        plotter.set_custom_config(palette=palette, figsize=figsize)
    
    # Load data
    print(f"\nLoading data: {sheet_name}")
    data = plotter.load_excel_data(excel_file_path, sheet_name)
    
    if data is None:
        print("Cannot load data, program ends")
        return
    
    # Select chart type
    print("\n=== Select Chart Type ===")
    print("Available chart types:")
    print("1. Bar Chart - suitable for categorical data comparison")
    print("2. Line Chart - suitable for time series data")
    print("3. Scatter Chart - suitable for two variable relationships")
    print("4. Heatmap - suitable for matrix data")
    print("5. Pie Chart - suitable for proportion data")
    print("6. All Charts - generate all chart types")
    
    chart_choice = input("Please select chart type (1-6, default: 6): ").strip()
    if not chart_choice:
        chart_choice = "6"
    
    # Get chart title
    chart_title = input("Chart title (default uses sheet name): ").strip()
    if not chart_title:
        chart_title = sheet_name
    
    # Plot charts
    print(f"\nGenerating charts...")
    
    if chart_choice == "1" or chart_choice == "6":
        plotter.plot_bar_chart(data, f"{chart_title} Bar Chart")
    
    if chart_choice == "2" or chart_choice == "6":
        plotter.plot_line_chart(data, f"{chart_title} Line Chart")
    
    if chart_choice == "3" or chart_choice == "6":
        plotter.plot_scatter_chart(data, f"{chart_title} Scatter Chart")
    
    if chart_choice == "4" or chart_choice == "6":
        plotter.plot_heatmap(data, f"{chart_title} Heatmap")
    
    if chart_choice == "5" or chart_choice == "6":
        plotter.plot_pie_chart(data)
    
    print(f"\n✓ Chart generation completed! Please check directory: {plotter.output_dir}")

def quick_plot(excel_file_path: str, sheet_name: str, chart_type: str = "all", output_dir: str = "./quick_output"):
    """
    Quick plotting function - no user interaction required
    
    Args:
        excel_file_path: Excel file path
        sheet_name: Sheet name
        chart_type: Chart type ("bar", "line", "scatter", "heatmap", "pie", "all")
        output_dir: Output directory
    """
    print(f"=== Quick Plot: {excel_file_path} - {sheet_name} ===")
    
    # Create plotter
    plotter = CustomPlotter(output_dir=output_dir)
    
    # Set default configuration
    plotter.set_custom_config(palette="vibrant_rainbow", figsize=(14, 8))
    
    # Load data
    data = plotter.load_excel_data(excel_file_path, sheet_name)
    if data is None:
        return
    
    # Plot charts
    if chart_type in ["bar", "all"]:
        plotter.plot_bar_chart(data, f"{sheet_name} Bar Chart")
    
    if chart_type in ["line", "all"]:
        plotter.plot_line_chart(data, f"{sheet_name} Line Chart")
    
    if chart_type in ["scatter", "all"]:
        plotter.plot_scatter_chart(data, f"{sheet_name} Scatter Chart")
    
    if chart_type in ["heatmap", "all"]:
        plotter.plot_heatmap(data, f"{sheet_name} Heatmap")
    
    if chart_type in ["pie", "all"]:
        plotter.plot_pie_chart(data)
    
    print(f"✓ Quick plotting completed! Output directory: {output_dir}")

if __name__ == "__main__":
    # Method 1: Interactive plotting
    main_program()
    
    # Method 2: Quick plotting (uncomment the code below to use)
    # quick_plot(
    #     excel_file_path="sample_data.xlsx",
    #     sheet_name="sales_data",
    #     chart_type="all",
    #     output_dir="./quick_output"
    # )
