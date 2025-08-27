
# Python Project: Interactive data analysis tool

## 1. Overview
This project is an interactive data analysis and visualization tool designed to simplify working with research data. Users can upload CSV files, explore data dynamically, apply multiple filters, and generate insightful visualizations. The interface provides preset graphs for frequently required analyses, making it user-friendly for both beginners and advanced users. The tool also supports exporting graphs for presentations or reports.

### 2. Prerequisites
- Standard Libraries: `tkinter`, `csv`
- External Libraries: `pandas`, `matplotlib`, `numpy`

### 3. Section 1: Browse File (Upload CSV File)
- Upload required CSV files (`tabdb.csv`, `playdb.csv`, `requestdb.csv`) for analysis using the "Browse" button.
- Click "Load" to import files.
- Successful load populates the Data Explorer; errors (e.g., no file selected) are shown to the user.

#### File Details
- `tabdb.csv`: Song details (tabs, difficulty level)
- `playdb.csv`: Song play counts and sources
- `requestdb.csv`: User song requests

### 4. Section 2: Data Explorer and Views
- Data Explorer displays data in a scrollable table, dynamically updating with new information.
- Views section lists available columns as checkboxes for real-time column selection/deselection.
- Changes in filters or loaded files update the Views section dynamically.

### 5. Section 3: Data Selection
- Refine datasets by applying up to three filters to specific columns using dropdowns and search.
- Clear filters to return to the unfiltered dataset.
- Filtered data updates immediately in Data Explorer and Views.
- Error messages are shown for invalid filters.

### 6. Section 4: Data Visualization
- Visualize data using bar charts, line charts, histograms, and pie charts.
- Preset graphs for common analyses (e.g., pie chart of songs by gender, bar chart by source/decade, cumulative line chart of songs played over time).
- Generate custom graphs and export them as PDFs.
- Graphs update dynamically based on filtered/unfiltered data.
- Error handling for missing files, invalid filters, or graph generation issues.

### 7. User Flow
1. Upload CSV files.
2. Explore and view data.
3. Select columns and apply filters.
4. Visualize and export graphs.

## Files
- `main.py`: Main entry point of the application.
- `gui.py`: Graphical user interface code.
- `playdb.csv`: Database of plays.
- `requestdb.csv`: Database of requests.
- `tabdb.csv`: Database of tables.
- `Final Report.pdf`: Project report and documentation.

## How to Run
1. Ensure you have Python 3.7+ installed.
2. Install required libraries:
   ```powershell
   pip install pandas matplotlib numpy
   ```
3. Run the application:
   ```powershell
   python main.py
   ```

## License
This project is for educational purposes.
