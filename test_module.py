# test_module.py
import pytest
from sea_level_predictor import draw_plot

def test_draw_heat_map_returns_figure():
    # Check if draw_plot returns a Matplotlib Axes object
    ax = draw_plot()
    assert ax is not None, "The draw_plot function should return a Matplotlib Axes object."
    assert hasattr(ax, "plot"), "The returned object should have a 'plot' method."

def test_plot_file_exists():
    import os
    draw_plot()
    assert os.path.isfile("sea_level_plot.png"), "Plot image file was not created."
