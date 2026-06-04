# Exploratory Analysis & Data Cleaning Studio
This directory contains a standalone Python data-science pipeline engineered to load, clean, analyze, and visualize raw inputs.

## Complete Setup Instructions for VS Code

Follow these instructions to configure and execute your notebooks in standard Visual Studio Code:

1. **Install Python**: Run `python --version` in your terminal. If missing, download it from [python.org](https://www.python.org/downloads/).
2. **Launch VS Code**: Open standard VS Code and drag-and-drop this folder in your workspace workspace.
3. **Install Packages**: Install mandatory packages by executing this code in your terminal:
   ```bash
   pip install pandas matplotlib seabed notebook jinja2
   ```
4. **Install Jupyter Extensions**: Navigate to VS Code Extension Marketplace (`Ctrl+Shift+X`) and install **Jupyter** by Microsoft.
5. **Open Interactive Notebook**: Double-click on `dataset_cleaning_project.ipynb`.
6. Select your Python system interpreter kernel on top-right, and run cells individually!

## Directory files
- `raw_dataset.csv`: Raw uncleaned database contains duplicates and format gaps.
- `cleaned_dataset.csv`: Final dataset output after running the Python script.
- `dataset_cleaning_project.ipynb`: Full Jupyter Notebook containing marked instructions.
- `run_pipeline.py`: Python executable file script.
