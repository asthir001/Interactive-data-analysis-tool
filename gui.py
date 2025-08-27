import tkinter as tk
from tkinter import *
from tkinter import filedialog, messagebox, ttk
from csv import *
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import main
from matplotlib.backends.backend_pdf import PdfPages

#main windiow attributes
root = Tk()
root.geometry("1400x900")
root.title("UKUELE Tuesday")

#global Variables
global filtered_dict
curr_fig = None
filtered_dict = {}
white = '#ffffff'
pink = "#e6f7ff"
light_blue = "#ffe6e6"


axis_options = ['year','type','gender','duration','language','source','difficulty']
drp_dn_list =["type","gender","language","source"]
txt_bx_list = ["year","difficulty","duration"]
sel_val = ''
column_validList = [
    'song',
    'artist',
    'year',
    'type',
    'gender',
    'duration',
    'language',
    'source',
    'date',
    'difficulty',
    'specialbooks'
]
order = [
    'Ascending',
    'Descending'
]
options = [
    'Histogram',
    'Line Graph',
    'Bar Graph',
    'Pie Chart'
]
tuesday_summary = pd.DataFrame()


#browse file function
def file_dialog_func():
    global tabdb_file 
    tabdb_file = filedialog.askopenfilename(initialdir="/", title="Select a File..", filetypes =(("CSV Files", "*.csv"), ("Text Files", "*.txt"), ("All Files", "*.*")), )
    label_loca1 = Label(frame1, text=tabdb_file,background=light_blue).place(x=90,y=47,width=125)

def file_dialog_func1():
    global playdb_file
    playdb_file = filedialog.askopenfilename(initialdir="/", title="Select a File..", filetypes =(("CSV Files", "*.csv"), ("Text Files", "*.txt"), ("All Files", "*.*")) )
    label_loca2 = Label(frame1, text=playdb_file,background=light_blue).place(x=91,y=81,width=125)

def file_dialog_func2():
    global requestdb_file 
    requestdb_file = filedialog.askopenfilename(initialdir="/", title="Select a File..", filetypes =(("CSV Files", "*.csv"), ("Text Files", "*.txt"), ("All Files", "*.*")) )
    label_loca3 = Label(frame1, text=requestdb_file,background=light_blue).place(x=90,y=116,width=125)
            
#load file function
def load_file_func():
    try:
        global tabdb_filename,raw_data,dframe_playdb,dframe_tabdb,col_list,tabdb_file,playdb_file,requestdb_file,playdb_filename
        tabdb_filename = r"{}".format(tabdb_file)
        dframe_tabdb = pd.read_csv(tabdb_filename)
        for col in dframe_tabdb.columns:
             if col == "tabber":
                 dframe_tabdb = dframe_tabdb.drop(columns="tabber")
                 raw_data = dframe_tabdb
             else:
                 continue
        if column_validList != list(dframe_tabdb.columns):
            return messagebox.showerror("Error","Wrong file selected, please select tabdb file")
        playdb_filename = r"{}".format(playdb_file)
        dframe_playdb = pd.read_csv(playdb_filename)
        if not dframe_playdb.empty:
            non_date_columns = dframe_playdb.columns[:2]
            date_columns = pd.to_datetime(dframe_playdb.columns[2:])
            dframe_playdb.columns = list(non_date_columns) + list(sorted(date_columns.strftime('%Y-%m-%d')))  # Temporarily update column names for sorting
        requestdb_filename = r"{}".format(requestdb_file)
        dframe_requestdb = pd.read_csv(requestdb_filename)
    except ValueError:
        messagebox.showerror("Info","File is invalid")
        return None
    except FileNotFoundError:
        messagebox.showerror("Info","No Such file exists, please select again")
        return None
    except NameError:
        messagebox.showerror("File not selected","Some files are not selected correctly, please select all 3 files again and click on Load.")
        return None  
    clr_data()
    col_list = list(dframe_tabdb.columns)
    update_df(dframe_tabdb)
    display_on_tv(dframe_tabdb)
    update_col_combo(col_list)
    crt_chkboxes(col_list)
    return dframe_tabdb,dframe_playdb

def create_collector():
    global previous_data
    stored_data = NONE  # Holds the current value, overridden on each call
    previous_data = None
    def collector(new_data=None):
        nonlocal stored_data  # Allow modification of the outer variable
        if new_data is not None:
            previous_data = stored_data
            stored_data =new_data  # Override stored data
        return stored_data  # Return the last stored data

    return collector


update_df = create_collector()


#tv view functions
def display_on_tv(u_dframe):
    def sort_column(tv, col, reverse):
        data = [(tv.set(k, col), k) for k in tv.get_children('')]
        data.sort(reverse=reverse, key=lambda x: x[0])
        for index, (_, k) in enumerate(data):
            tv.move(k, '', index)
        tv.heading(col, command=lambda: sort_column(tv, col, not reverse))
    rows_columns_count(u_dframe)
    update_df(u_dframe)
    tv["columns"] = list(u_dframe.columns)
    tv["show"] = "headings"
    for column in tv["columns"]:
        tv.heading(column, text=column, command=lambda col=column: sort_column(tv, col, False))
    
    tv.delete(*tv.get_children())
    dframe_rows = u_dframe.to_numpy().tolist()
    for row in dframe_rows:
        tv.insert("","end", values=row)

#function for counting no. of rows currently available on data explorer
def rows_columns_count(u_dframe): #call for updating rows and columns count
    rows = range(len(u_dframe))
    countlabel = Label(root, text="No. of Rows: " + str(rows),font=("Arial",10)).place(x=340,y=763)

#function for clear button in data explorer 
def clr_data():
    tv.delete(*tv.get_children())

'''
Views handling functions
'''
#function for checkboxes, show/hide columns in views
def on_chkbox_change(chkboxesvalue, variable):
    tv.column(chkboxesvalue, width=200, stretch=True) if variable.get() else tv.column(chkboxesvalue, width=0, stretch=False)

#function for creating checkboxes, show/hide columns in views   
def crt_chkboxes(columns):
    xaxis = 80
    yaxis= 20
    xaxis2 = 80
    yaxis2 = 40
    for column in columns:
        var = tk.BooleanVar(value=True)
        if xaxis <= 450:
            checkbox = tk.Checkbutton(frame5, text=column, variable=var,command=lambda v=column, var=var: on_chkbox_change(v, var),bg=light_blue)
            checkbox.place(x=xaxis,y=yaxis)
            xaxis += 73
        else:
            checkbox = tk.Checkbutton(frame5, text=column, variable=var,command=lambda v=column, var=var: on_chkbox_change(v, var),bg=light_blue)
            checkbox.place(x=xaxis2,y=yaxis2)
            xaxis2 += 73
            
#Clears tv data
def view_avail_column_clr():
    for wid in frame5.winfo_children():
        wid.destroy()
#Checks graph type selection in Data Visualisation frame
def selected_graphtype(event):
    global gra_type
    gra_type = graphs_combo.get()
    if gra_type == "Line Graph":
        xaxis_combo.place_forget()
        xaxis_label.place_forget()
        ent.place(x=90,y=38,width=85)
        year_range.place(x=1,y=35,width=83)
    else:
        ent.place_forget()
        year_range.place_forget()
        xaxis_combo.place(x=50,y=38,width=83)
        xaxis_label.place(x=1,y=35)
        
#Function for generate graph button in Data Visualisation frame
def generate_graph():
    global gra_type,playdb_filename,curr_fig
    returned_tabdb = pd.DataFrame()
    returned_tuesday_summary = pd.DataFrame()
    local_playdb = pd.read_csv(playdb_filename)
    #selected values for graph
    xaxis_value = xaxis_combo.get()
    line_graph = ent.get()
    u_data = update_df()
    # returned_tuesday_summary = pd.DataFrame()
    #values for graph
    if xaxis_value:
        if xaxis_value == 'gender':
            diff = {key: value for key, value in main.gender(u_data).items() if isinstance(key, str)}
            keys = list(diff.keys())
            values = list(diff.values())
        elif xaxis_value == 'type':
            diff = {key: value for key, value in main.filter_type(u_data).items() if isinstance(key, str)}
            keys = list(diff.keys())
            values = list(diff.values())
        elif xaxis_value == 'difficulty':  # Fixed typo from 'diffculty' to 'difficulty'
            diff = {key: len(value) for key, value in main.difficulty_range(u_data).items()}
            keys = list(diff.keys())
            values = list(diff.values())
        elif xaxis_value == 'source':
            diff = {key: value for key, value in main.source(u_data).items() if isinstance(key, str)}
            keys = list(diff.keys())
            values = list(diff.values())
        elif xaxis_value == 'language':
            diff = {key: value for key, value in main.language(u_data).items() if isinstance(key, str)}
            keys = list(diff.keys())
            values = list(diff.values())
        elif xaxis_value == 'duration':
            diff = {key: value for key, value in main.duration_range(u_data).items()}
            keys = list(diff.keys())
            values = list(diff.values())
        elif xaxis_value == 'year':
            diff = {key: len(value) for key, value in main.year_range(u_data).items()}
            keys = list(diff.keys())
            values = list(diff.values())
        else:
           messagebox.showerror("Info", "Invalid x-axis value")  # Provide feedback for invalid x-axis values
    elif line_graph:
        returned_tabdb,returned_tuesday_summary,error_info = main.merge_playdb_tabdb(line_graph, local_playdb,u_data)
        if not returned_tabdb.empty and not returned_tuesday_summary.empty:
            returned_tuesday_summary['cumulative_count'] = returned_tabdb['Total'].cumsum()
        elif error_info:
            return messagebox.showerror('info',error_info)
        else:
             return messagebox.showerror('info','Please check the data and try again')
    else:
            messagebox.showerror("Info", "Please select Graph type and x-axis value")

        #plotting graph
    fig, axi = plt.subplots(figsize=(3,3))
    if gra_type == "Histogram":
        axi.bar(keys, values, color='skyblue', edgecolor='black')
        axi.set_xlabel('Keys', fontsize = 4, labelpad= 0)
        axi.set_xticklabels (keys, fontsize = 4)
        axi.set_ylabel('Values (Frequency)', fontsize=5)
        axi.set_yticklabels (keys, fontsize = 5)
        axi.set_title('Histogram based on ' + str(xaxis_value), fontsize=6)
    elif gra_type == "Bar Graph":
        axi.bar(keys, values, color='skyblue', edgecolor='black')
        axi.set_xlabel('Keys', fontsize = 4, labelpad= 0)
        axi.set_xticklabels (keys, fontsize = 4)
        axi.set_ylabel('Values (Frequency)', fontsize=5)
        axi.set_yticklabels (keys, fontsize = 5)
        axi.set_title(f"{gra_type} based on {xaxis_value}", fontsize=6)
    elif gra_type == "Pie Chart":
        axi.pie(values, labels=keys, colors=['skyblue'] * len(keys), wedgeprops={'edgecolor': 'black'}, autopct='%1.1f%%', startangle=90)
        axi.set_title(f"{gra_type} based on {xaxis_value}", fontsize=6)
    elif gra_type == "Line Graph":
        fig = plot_line_graph(returned_tuesday_summary)

    fig.tight_layout()
    curr_fig = fig  # Store the generated figure
    canvas = FigureCanvasTkAgg(fig, master=frame4)
    canvas.get_tk_widget().place(x=5, y=0, width=485,height=365)
    canvas.draw()
    if curr_fig:
        currentExport_button.place(x=1317,y=262,height=20)
    else:
        currentExport_button.place_forget

def download_graph():
    if curr_fig is None:
        messagebox.showerror()
        return
    download_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
    )
    if download_path:
        curr_fig.savefig(download_path)
        messagebox.showinfo("Success", f"Graph successfully saved to {download_path}")

'''
Preset graph functions in Data Visualisation frame
'''

def hist1_func():
    global curr_fig
    if 'raw_data' not in locals() and 'raw_data' not in globals():
        messagebox.showerror('Error',"Please load data or check the data loaded.")
    else:
        diff = {key: len(value) for key,value in main.difficulty_range(raw_data).items()}
        keys = list(diff.keys())
        values = list(diff.values())
        fig, axi = plt.subplots(figsize=(3,3))
        axi.bar(keys, values, color='skyblue', edgecolor='black')
        axi.set_xlabel('Difficulty Range', fontsize = 4, labelpad= 0)
        axi.set_xticklabels(keys,fontsize =4,rotation=70)
        axi.set_ylabel('Values (Frequency)',fontsize=5)
        axi.set_yticklabels (keys, fontsize = 5)
        axi.set_title('Histogram of based on difficulty range',fontsize=6)
        curr_fig = fig
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=frame4)
        canvas.get_tk_widget().place(x=5, y=0, width=485,height=365)
        canvas.draw()
        
def hist2_func():
    global curr_fig
    if 'raw_data' not in locals() and 'raw_data' not in globals():
        messagebox.showerror('Error',"Please load data or check the data loaded.")
    else:
        diff = main.duration_range(raw_data).items()
        items_list = list(diff)
        keys_list = [item[0] for item in items_list]
        values_list = [item[1] for item in items_list]
        fig, axi = plt.subplots(figsize=(3,3))
        axi.bar(keys_list, values_list, color='skyblue', edgecolor='black')
        axi.set_xlabel("Duration Range", fontsize = 4, labelpad= 0)
        axi.set_xticklabels(keys_list,fontsize =4,rotation=70)
        axi.set_ylabel('Values (Frequency)',fontsize=5)
        axi.set_yticklabels (keys_list, fontsize = 5)
        axi.set_title('Histogram of based on duration range',fontsize=6)
        curr_fig = fig
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=frame4)
        canvas.get_tk_widget().place(x=5, y=0, width=485,height=365)
        canvas.draw()
    
def bar1_func():    
    global curr_fig
    if 'raw_data' not in locals() and 'raw_data' not in globals():
        messagebox.showerror('Error',"Please load data or check the data loaded.")
    else:
        diff = {key: value for key, value in main.language(raw_data).items() if isinstance(key, str)}
        keys = list(diff.keys())
        values = list(diff.values())
        fig, axi = plt.subplots(figsize=(3,3))
        axi.bar(keys, values, color='skyblue', edgecolor='black')
        axi.set_xlabel("Language",labelpad=0,fontsize=4)
        axi.set_xticklabels(keys,fontsize =4,rotation=70)
        axi.set_ylabel('Values (Frequency)',fontsize=5)
        axi.set_yticklabels (keys, fontsize = 5)
        axi.set_title('Bar chart of based on language',fontsize=6)
        curr_fig = fig
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=frame4)
        canvas.get_tk_widget().place(x=5, y=0, width=485,height=365)
        canvas.draw()

def bar2_func():
    global curr_fig
    if 'raw_data' not in locals() and 'raw_data' not in globals():
        messagebox.showerror('Error',"Please load data or check the data loaded.")
    else:
        diff = {key: value for key, value in main.source(raw_data).items() if isinstance(key, str)}
        keys = list(diff.keys())
        values = list(diff.values())
        fig, axi = plt.subplots(figsize=(3,3))
        axi.bar(keys, values, color='skyblue', edgecolor='black')
        axi.set_xlabel("Source", fontsize = 4, labelpad= 0)
        axi.set_xticklabels(keys, fontsize = 4)
        axi.set_ylabel('Values (Frequency)',fontsize=5)
        axi.set_yticklabels (keys, fontsize = 5)
        axi.set_title('Bar Chart based on source ',fontsize=6)
        curr_fig = fig
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=frame4)
        canvas.get_tk_widget().place(x=5, y=0, width=485,height=365)
        canvas.draw()
    
def bar3_func():
    global curr_fig
    if 'raw_data' not in locals() and 'raw_data' not in globals():
        messagebox.showerror('Error',"Please load data or check the data loaded.")
    else:
        diff = {key: len(value) for key, value in main.year_range(raw_data).items()}
        keys = list(diff.keys())
        values = list(diff.values())
        fig, axi = plt.subplots(figsize=(3,3))
        axi.bar(keys, values, color='skyblue', edgecolor='black')
        axi.set_xlabel("Year Range", fontsize = 4, labelpad= 0)
        axi.set_xticklabels (keys, fontsize = 4)
        axi.set_ylabel('Values (Frequency)',fontsize=5)
        axi.set_yticklabels (keys, fontsize = 5)
        axi.set_title('Bar chart based on year range',fontsize=6)
        curr_fig = fig
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=frame4)
        canvas.get_tk_widget().place(x=5, y=0, width=485,height=365)
        canvas.draw()

def line_func():
    global tuesday_summary,raw_data
    local_playdb = pd.read_csv(playdb_filename)
    merged_df = pd.DataFrame()
    if not tuesday_summary.empty:
        fig = plot_line_graph(tuesday_summary)
        fig.tight_layout()
        # Embed the plot in the Tkinter frame
        canvas = FigureCanvasTkAgg(fig, master=frame4)
        canvas_widget = canvas.get_tk_widget()
        canvas_widget.place(x=5, y=0, width=485, height=360)
        canvas.draw()
    else:
        non_date_columns = local_playdb.columns[:2]
        date_columns = pd.to_datetime(local_playdb.columns[2:]).sort_values()
        local_playdb.columns = list(non_date_columns) + list(sorted(date_columns.strftime('%Y-%m-%d')))  # Temporarily update column names for sorting
        local_playdb.iloc[:, 2:] = local_playdb.iloc[:, 2:].map(lambda x: 1 if x > 1 else x)
        local_playdb['Total'] = local_playdb.iloc[:, 2:].sum(axis=1)
        merged_df = pd.merge(raw_data, local_playdb[['song', 'Total']], on='song', how='right')
        raw_data['Total'] = merged_df['Total']
        local_playdb.columns = pd.to_datetime(local_playdb.columns, errors='coerce', format='%Y-%m-%d')
        local_playdb = local_playdb.dropna(axis=1, how='all')
        tuesday_columns = local_playdb[date_columns]
        tuesday_totals = tuesday_columns.sum(axis=0)
        tuesday_summary = pd.DataFrame({
            'date': pd.to_datetime(tuesday_totals.index),  # Convert to datetime
            'count': tuesday_totals.values})              # Sum of songs played on each date
        tuesday_summary['cumulative_count'] = raw_data['Total'].cumsum()
        # Plot the cumulative line chart
        fig = plot_line_graph(tuesday_summary)
        fig.tight_layout()
        # Embed the plot in the Tkinter frame
        canvas = FigureCanvasTkAgg(fig, master=frame4)
        canvas_widget = canvas.get_tk_widget()
        canvas_widget.place(x=5, y=0, width=485, height=360)
        canvas.draw()
          
def pie_func():
    global curr_fig
    if 'raw_data' not in locals() and 'raw_data' not in globals():
        messagebox.showerror('Error',"Please load data or check the data loaded.")
    else:
        data = main.gender(raw_data)
        # Create a pie chart
        fig, axi = plt.subplots(figsize=(3,3))
        axi.pie(data.values(), labels=data.keys(), autopct='%1.1f%%', startangle=90)
        axi.set_title('Distribution of Gender',fontsize=6)
        curr_fig = fig
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=frame4)
        canvas.get_tk_widget().place(x=5, y=0, width=485,height=365)
        canvas.draw()
   
def plot_line_graph(tuesday_summary):
    global curr_fig  # Ensure global if needed outside

    # Validate and preprocess data
    if tuesday_summary.empty:
        print("tuesday_summary is empty. Cannot plot.")
        return
    tuesday_summary['date'] = pd.to_datetime(tuesday_summary['date'])  # Ensure dates are valid
    
    fig, axi = plt.subplots(figsize=(3,3))
    # Create the figure and axis
    axi.plot(
        tuesday_summary['date'],
        tuesday_summary['cumulative_count'],
        marker='o',
        markersize=3,
        label='Cumulative Songs Played'
    )
    
    # Set titles and labels
    axi.set_title('Cumulative Songs Played on Tuesdays', fontsize=6)
    axi.set_xlabel('Date', fontsize = 4, labelpad= 0)
    axi.set_ylabel('Cumulative Count', fontsize=5)
    axi.xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y-%m-%d'))
    axi.xaxis.set_major_locator(plt.matplotlib.dates.AutoDateLocator())
    axi.tick_params(axis='x', labelsize=3, rotation=70)
    axi.tick_params(axis='y', labelsize=4)
    # Add grid and layout adjustments
    axi.grid(True, linestyle='--', alpha=0.7)

    # Embed the plot in the Tkinter frame
    canvas = FigureCanvasTkAgg(fig, master=frame4)
    canvas_widget = canvas.get_tk_widget()
    canvas_widget.place(x=5, y=0, width=485, height=365)
    canvas.draw()
    return fig
    
'''Functions for pdf generation of graphs'''

def pdf_buttonfunc():
    graph_list = [bar1_func,bar2_func,bar3_func,pie_func,hist1_func,hist2_func,line_func]
    export_graphs_to_pdf(graph_list, "output_graphs.pdf")

def export_graphs_to_pdf(graph_functions, pdf_filename):
    with PdfPages(pdf_filename) as pdf:
        for plot_function in graph_functions:
            plt.figure()  # Create a new figure for each plot
            plot_function()  # Call the plotting function
            pdf.savefig()  # Save the current figure to the PDF
            plt.close()  # Close the figure to free memory
    success_msg = (f"Graphs have been exported to {pdf_filename}")
    messagebox.showinfo('Success',success_msg)


# functions for data selection frame    
def update_col_combo(columns):
    global col_combosha
    col_combosha['values']=columns

def clr_frame3():
    global filtered_dict, previous_data,dframe_tabdb, col_combosha,type_combosha,searchlis_label
    #global last_update_data
    if filtered_dict:
        if len(filtered_dict)>=1:
            filtered_dict.clear()
            load_file_func()
            clr_button.place_forget()
            Add_button.place_forget()
            gen_graph_button.place_forget()
            search_button.place(x=900,y=212)
            searchlis_label = Label(frame3, text=str(''),font=('Arial',10),bg=light_blue).place(x=80,y=92,width=350)
        else:
            for wid in frame3.winfo_children():
                wid.destroy()     
            search_button.place(x=900,y=212)
    else:
        for wid in frame3.winfo_children():
            wid.destroy()  
        search_button.place(x=900,y=212)

def clr_col_type():
    global type_combosha, type_combo, label_from, from_entry, label_filterinfo5
    label_filterinfo5.place_forget()
    type_combosha.place_forget()
    type_combo.place_forget()
    label_from.place_forget()
    from_entry.place_forget()
    not_avl.place_forget()


def selected_column(event):
    global sel_val
    sel_val = col_combosha.get()
    #clr_frame3()
    if sel_val in txt_bx_list:
        range_dataselec()
    elif sel_val in drp_dn_list:
        data_select()
        filter_type(sel_val)
        #fill_type_dd()
    else:
        filter_not_avl() # need to put something a warning message stating we cannot filter based on these column

def filter_not_avl():
    global not_avl
    warning_msg = (f"Filter not Available for '{sel_val}' ")
    not_avl['text'] = warning_msg
    # not_avl = Label(frame3, text=warning_msg, font=('Arial',12),fg="red")
    not_avl.place(x=170,y=62)
    
    
def range_dataselec():
    global from_entry,label_from,type_combosha
    # label_from = Label(frame3, text="Range or a value  ", font=('Arial',12))
    label_from.place(x=170,y=62)
    from_entry.place(x=300, y=65,width=90,)
    from_entry.delete(0, tk.END)  # Clear existing text
    from_entry.insert(0, "")  # Insert the desired value
    if type_combosha or type_combosha.winfo_exists():
        type_combosha.place_forget()
        type_combo.pack_forget()
        label_filterinfo5.place_forget()
        not_avl.place_forget()

def data_select():
    global label_filterinfo5,type_combosha,from_entry,type_combo
    label_filterinfo5.place(x=170,y=62)
    type_combosha.place(x=210, y=65,width=90)
    type_combo.set("")
    if from_entry or from_entry.winfo_exists():
        from_entry.place_forget()
        label_from.place_forget()
        not_avl.place_forget()
    

def search_list(temp_dict):
    global filtered_dict,searchlis_label
    if len(filtered_dict)>0:
        for key, value in temp_dict.items():
            filtered_dict[key] = value
            searchlis_label = Label(frame3, text=str(filtered_dict),font=('Arial',10),bg=white).place(x=80,y=92)
            Add_button.place(x=900,y=212)
            clr_button.place(x=970,y=212)
            gen_graph_button.place(x=5,y=170)
    else:
        filtered_dict = temp_dict
        searchlis_label = Label(frame3, text=str(filtered_dict),font=('Arial',10),bg=white).place(x=80,y=92)
        Add_button.place(x=900,y=212)
        clr_button.place(x=970,y=212)
        gen_graph_button.place(x=5,y=170)
    return filtered_dict

     
def filter_type(sel_val):
    dframe = update_df()
    if sel_val in dframe.columns:
        f_type = dframe[sel_val]
        f_type = list(set(f_type.str.lower()))
        fill_type_dd(f_type)

def fill_type_dd(f_type):
    global type_combo
    if f_type:
        type_combo['values'] = f_type
        type_combo.place(x=210, y=65, width=90)
    else:
        if 'type_combo' in globals() and type_combo.winfo_exists():
            type_combo.destroy()  # Properly destroy the widget if it exists

    

def get_filter_type(event=None):
    global type_val
    try:
        if not 'type_combo' in globals() or not type_combo.winfo_exists():
            return False
        type_val = type_combo.get()
        if not type_val:  # Check if type_val is empty
            return False
        return True
    except Exception as e:
        print(f"Error in get_filter_type: {e}")
        return False

     
def execute_filter():
    global filtered_dict
    try:
        if filtered_dict.__len__()<3:
            if sel_val in drp_dn_list:
                if type_val:
                    proceed_dd_filter(sel_val,type_val)
                else:
                    messagebox.showerror('Error','Please select the values for the filter')
            elif sel_val in txt_bx_list:
                value = from_entry.get()
                if value:
                    proceed_tb_filter(sel_val,value)
                else:
                    messagebox.showerror('Error','Please enter range or value for the filter')
            else:
                messagebox.showerror('Error','Please enter range or value for the filter')
        else:
            messagebox.showerror('Error','No more filters can be applied(Max allowed = 3)')
    except ValueError as e:
        messagebox.showerror('Error',e)
        
    
def proceed_tb_filter(key,value):
    global dframe_tabdb
    temp_dict ={}
    temp_dict[key]=value
    if key in dframe_tabdb.columns:
        if key == 'duration':
            dframe = update_df()
            retruned_dframe,error_info = main.slist_by_duration(value, update_df())
            if retruned_dframe.empty:
                messagebox.showerror('Info',error_info)
            else:
                apply_filter(retruned_dframe,temp_dict)
        
        elif key == 'difficulty':
            retruned_dframe,error_info = main.slist_by_difficulty(value, update_df())
            if retruned_dframe.empty:
                messagebox.showerror('Info',error_info)
            else:
                apply_filter(retruned_dframe,temp_dict)
        
        elif key == 'year':
            retruned_dframe,error_info = main.slist_by_year(value, update_df())
            if retruned_dframe.empty:
                messagebox.showerror('Info',error_info)
            else:
                apply_filter(retruned_dframe,temp_dict)
        else:
            messagebox.showerror('Info',"Invalid Key")
    else:
        raise ValueError("from_entry is empty.") 

def proceed_dd_filter(key,value):
    global dframe_tabdb
    temp_dict ={}
    temp_dict[key]=value
    if get_filter_type():
        temp_dict[sel_val] = type_val
        if key in dframe_tabdb.columns:
            if key == 'gender':
                retruned_dframe = main.slist_by_gender(type_val, update_df())
                apply_filter(retruned_dframe,temp_dict)
            elif key == 'language':
                retruned_dframe = main.slist_by_language(type_val, update_df())
                apply_filter(retruned_dframe,temp_dict)
            elif key == 'source':
                retruned_dframe = main.slist_by_source(type_val, update_df())
                apply_filter(retruned_dframe,temp_dict)
            elif key == 'type':
                retruned_dframe = main.slist_by_type(type_val, update_df())
                apply_filter(retruned_dframe,temp_dict)
            else:
                messagebox.showerror('Info',"Invalid Key")
    else:
        messagebox.showerror('Error','Please select the values for the filter')        
        

def apply_filter(dframe_tabdb,temp_dict):
    global col_list, col_combosha
    clr_data()
    display_on_tv(dframe_tabdb)
    view_avail_column_clr()
    crt_chkboxes(dframe_tabdb.columns)
    clr_col_type()
    search_list(temp_dict)
    if temp_dict:
        if sel_val in col_list:
            col_list.remove(sel_val)
    col_combosha.set("")
    type_combosha.set("")
    update_col_combo(col_list)
            
def clr_all():
    for wid in frame3.winfo_children():
        wid.destroy()     
                   
'''
Main GUI Code
'''

#main heading attributes
title = Label(root, text="UKUELE Tuesday", font=('Arial',18),bg=pink)
title.place(x=580,y=0)
title2 = Label(root, text="Lets dig deep in the research data of UKUELE Tuesday", font=('Arial',12),bg=pink)
title2.place(x=490,y=30)

#Browse frame 
frame1 = LabelFrame(root, text="Import CSV File",font=('Arial',14),bg=light_blue)
frame1.place(x=20,y=70,width=300,height=210)

label_info = Label(frame1,text="Upload tabdb,playdb and requestdb",font=('Arial',12),bg=light_blue).place(x=3,y=0)
label_info2 = Label(frame1,text="below:",font=('Arial',12),bg=light_blue).place(x=3,y=20)

label_def = ttk.Label(frame1, text="tabdb File      :",font=('Arial',10),background=light_blue).place(x=3,y=47)
label_loca = ttk.Label(frame1, text="No File Selected..",font=('Arial',10),background=light_blue).place(x=90,y=47)
browse_btn = Button(frame1, text="Browse", font=('Arial',10) ,bg=white,command=lambda: file_dialog_func()).place(x=230,y=45,width=60,height=25)

label_def1 = ttk.Label(frame1, text="playdb File     :",font=('Arial',10),background=light_blue).place(x=3,y=82,width=200)
label_loca1 = ttk.Label(frame1, text="No File Selected..",font=('Arial',10),background=light_blue).place(x=90,y=82,width=200)
browse_btn1 = Button(frame1, text="Browse", font=('Arial',10),bg=white,command=lambda: file_dialog_func1()).place(x=230,y=80,width=60,height=25)

label_def2 = ttk.Label(frame1, text="requestdb File: ",font=('Arial',10),background=light_blue).place(x=3,y=117,width=200)
label_loca2 = ttk.Label(frame1, text="No File Selected..",font=('Arial',10),background=light_blue).place(x=90,y=117,width=200)
browse_btn2 = Button(frame1, text="Browse", font=('Arial',10),bg=white,command=lambda: file_dialog_func2()).place(x=230,y=115,width=60,height=25)

load_btn = Button(frame1, text="Load", font=('Arial',10),bg=white , command=load_file_func).place(x=230,y=147,width=60,height=25)

#Tree View Frame
frame2 = LabelFrame(root, text="Data Explorer",font=('Arial',14),bg=light_blue)
frame2.place(x=330,y=70,width=550,height=720)
tv = ttk.Treeview(frame2,padding=5)
tv.place(relheight=0.95,relwidth=0.96)
tvscrolly = ttk.Scrollbar(frame2,orient='vertical',command=tv.yview)
tvscrollx = ttk.Scrollbar(frame2,orient='horizontal',command=tv.xview)
tv.config(xscrollcommand=tvscrollx.set,yscrollcommand=tvscrolly.set)
tvscrollx.pack(side='bottom', fill="x",pady=20)
tvscrolly.pack(side="right", fill="y")


root.configure(bg=pink)  # Very light blue background


#frame for data selection
frame3 = LabelFrame(root, text="Data Selection",font=('Arial',14),bg=light_blue)
frame3.place(x=890,y=70,width=500,height=180)
label_filterinfo = Label(root, text="Use this section to query the data. Choose a field from the list and",font=('Arial',12),bg=light_blue)
label_filterinfo.place(x=900,y=93)
label_filterinfo2 = Label(root, text="click Search to display the results in the Data Explorer.",font=('Arial',12),bg=light_blue)
label_filterinfo2.place(x=900,y=115)
label_filterinfo3 = Label(root, text="Filter By:", font=('Arial',12),bg=light_blue)
label_filterinfo3.place(x=900,y=137)
label_filterinfo4 = Label(root, text="Columns", font=('Arial',12),bg=light_blue)
label_filterinfo4.place(x=900,y=159)
col_combosha = ttk.Combobox(root, values=None)
col_combosha.current(None)
col_combosha.bind("<<ComboboxSelected>>",selected_column)
col_combosha.place(x=972,y=160,height=21,width=90)
current_selection = Label(root,text="Selection:",font=('Arial',12),bg=light_blue).place(x=900,y=185)
search_button = Button(root, text="Search", font=('Arial',10),bg=white,command=execute_filter)
search_button.place(x=900,y=212)
Add_button = Button(root, text="Add Filter", font=('Arial',10),bg=white,command=execute_filter)
clr_button = Button(root, text="Clear", font=('Arial',10),bg=white,command=clr_frame3)

frame4 = LabelFrame(root, text="Data Visualization",font=('Arial',14),bg=light_blue)
frame4.place(x=890,y=250,width=500,height=640)
fig, axi = plt.subplots()
canvas = FigureCanvasTkAgg(fig, master=frame4)
canvas.get_tk_widget().place(x=5, y=10, width=485,height=350)
searchlis_label = None


#Frame for RunTime Data Selection
type_combosha = ttk.Combobox(frame3, values='')
type_combosha.current(None)
type_combosha.bind("<<ComboboxSelected>>")
type_combo = ttk.Combobox(frame3, values=None)
type_combo.current(None)
type_combo.bind("<<ComboboxSelected>>", get_filter_type)

label_from = Label(frame3, text="Range or a value  ", font=('Arial',12),bg=light_blue)
label_filterinfo5 = Label(frame3, text="Type", font=('Arial',12),bg=light_blue)
from_entry = Entry(frame3)

not_avl = Label(frame3, text=NONE, font=('Arial',12),fg="red")

#frame for data visualization
frame4 = LabelFrame(root, text="Data Visualization",font=('Arial',14),bg=light_blue)
frame4.place(x=890,y=250,width=500,height=640)
fig, axi = plt.subplots()
canvas = FigureCanvasTkAgg(fig, master=frame4)
canvas.get_tk_widget().place(x=5, y=10, width=485,height=350)
searchlis_label = None

#frame for graph settings
frame6 = LabelFrame(frame4,text="Settings",font=('Arial',14),bg=light_blue)
frame6.place(x=5,y=365,height=245,width=190)
graphs_combo = ttk.Combobox(frame6, values=options)
graphs_combo.current(None)
graphs_combo.bind("<<ComboboxSelected>>",selected_graphtype)
graphs_combo.place(x=90,y=5,height=21,width=83)
graph_label = Label(frame6, text="Graph Type",bg=light_blue , font=('Arial',12)).place(x=1,y=5)
xaxis_label = Label(frame6, text="x-axis",bg=light_blue,font=('Arial',12),background=light_blue)
xaxis_combo = ttk.Combobox(frame6,value=axis_options)
xaxis_combo.current(None)
xaxis_combo.bind("<<ComboboxSelected>>")
ent = Entry(frame6)
year_range = Label(frame6,text="Year Range", font=('Arial',10),background=light_blue)
gen_graph_button = Button(frame6,text="Generate", font=('Arial',12),command=generate_graph,bg=white)
#gen_graph_button.place(x=5,y=170)


#frame for Preset Graphs
frame7 = LabelFrame(root,text="Preset Graphs",bg=light_blue,font=('Arial',14))
frame7.place(x=1090,y=639,height=245,width=293)
label_hist1 = Label(frame7, text="A histogram of the songs by difficulty level",font=('Arial',10),bg=light_blue).place(x=1,y=5)
hist1_button = Button(frame7,command=hist1_func,borderwidth=4).place(x=260,y=8,height=18,width=18)
label_hist2 = Label(frame7, text="A histogram of the songs by duration",font=('Arial',10),bg=light_blue).place(x=1,y=25)
hist2_button = Button(frame7,command=hist2_func,borderwidth=4).place(x=260,y=28,height=18,width=18)
label_bar1 = Label(frame7,text="A bar chart of the songs by language",font=('Arial',10),bg=light_blue).place(x=1,y=45)
bar1_button = Button(frame7,command=bar1_func,borderwidth=4).place(x=260,y=48,height=18,width=18)
label_bar2 = Label(frame7,text="A bar chart of the songs by source",font=('Arial',10),bg=light_blue).place(x=1,y=65)
bar2_button = Button(frame7,command=bar2_func,borderwidth=4).place(x=260,y=68,height=18,width=18)
label_bar3 = Label(frame7,text="A bar chart of the songs by decade",font=('Arial',10),bg=light_blue).place(x=1,y=85)
bar3_button = Button(frame7,command=bar3_func,borderwidth=4).place(x=260,y=88,height=18,width=18)
label_line = Label(frame7,text="A cumulative line chart of the number",font=('Arial',10),bg=light_blue).place(x=1,y=105)
line_button = Button(frame7,command=line_func,borderwidth=4).place(x=260,y=108,height=18,width=18)
label_line2 = Label(frame7,text="of songs played each Tuesday",font=('Arial',10),bg=light_blue).place(x=1,y=125)
label_pie = Label(frame7,text="A pie chart of the songs by gender",font=('Arial',10),bg=light_blue).place(x=1,y=145)
pie_button = Button(frame7,command=pie_func,borderwidth=4).place(x=260,y=148,height=18,width=18)
pdf_button = Button(frame7, text="Export to PDF", font=('Arial',11),bg=white,command=pdf_buttonfunc).place(x=5,y=171)

#frame for views
frame5 = LabelFrame(root,text="Views",font=('Arial',14),bg=light_blue)
frame5.place(x=330,y=790,width=550,height=100)
label_viewinfo = Label(root,text="Select which columns to display in data explorer.",font=('Arial',12),bg=light_blue).place(x=335,y=813)
label_availcol = Label(root,text="Available:",font=('Arial',12),bg=light_blue).place(x=335,y=840)

#frame for readme
frame8 = LabelFrame(root, text="Read Me",bg=light_blue,font=('Arial',14)).place(x=20,y=281,width=300,height=610)
info_readme = Label(root, text="""The program is an interactive data analysis""", font=('Arial',11),bg=light_blue).place(x=25,y=305)
info_readme1 = Label(root, text="""and visualization tool designed to simplify""", font=('Arial',11),bg=light_blue).place(x=25,y=325)
info_readme2 = Label(root, text="""working with research data. Users can""", font=('Arial',11),bg=light_blue).place(x=25,y=345)
info_readm3 = Label(root, text="""upload the CSV files, explore the data""", font=('Arial',11),bg=light_blue).place(x=25,y=365)
info_readm4 = Label(root, text="""dynamically, they can apply multiple filters,""", font=('Arial',11),bg=light_blue).place(x=25,y=385)
info_readm5 = Label(root, text="""and further they can generate insightful""", font=('Arial',11),bg=light_blue).place(x=25,y=405)
info_readm6 = Label(root, text="""visualizations.""", font=('Arial',11),bg=light_blue).place(x=25,y=425)
info_readm7 = Label(root, text="""Data Explorer.""", font=('Arial',14),bg=light_blue).place(x=25,y=445)
info_readm8 = Label(root, text="""In the data explorer, the data at every step """, font=('Arial',11),bg=light_blue).place(x=25,y=471)
info_readm9 = Label(root, text="""can be viewed in a tabular format and""", font=('Arial',11),bg=light_blue).place(x=25,y=491)
info_readm10 = Label(root, text="""the content of the data will be received""", font=('Arial',11),bg=light_blue).place(x=25,y=511)
info_readm11 = Label(root, text="""dynamically. Views section dynamically""", font=('Arial',11),bg=light_blue).place(x=25,y=531)
info_readm12 = Label(root, text="""lists available columns in the dataset.""", font=('Arial',11),bg=light_blue).place(x=25,y=551)
info_readm14 = Label(root, text="""Users can select/deselec columns using""", font=('Arial',11),bg=light_blue).place(x=25,y=571)
info_readm15 = Label(root, text="""checkboxes.""", font=('Arial',11),bg=light_blue).place(x=25,y=591)
info_readm14= Label(root, text="""Data Selection""", font=('Arial',14),bg=light_blue).place(x=25,y=611)
info_readm15= Label(root, text="""To Refine datasets by applying filters to""", font=('Arial',11),bg=light_blue).place(x=25,y=635)
info_readm16= Label(root, text="""specific columns. Max filters that can be""", font=('Arial',11),bg=light_blue).place(x=25,y=655)
info_readm17= Label(root, text="""applied are 3.""", font=('Arial',11),bg=light_blue).place(x=25,y=675)
info_readm18= Label(root, text="""Formats for input filters:""", font=('Arial',11,"bold"),bg=light_blue).place(x=25,y=695)
info_readm19= Label(root, text="""Year(in Years): YYYY or YYYY-YYYY""", font=('Arial',11),bg=light_blue).place(x=25,y=715)
info_readm20= Label(root, text="""Duration(in int): NN or NN-NN""", font=('Arial',11),bg=light_blue).place(x=25,y=735)
info_readm21= Label(root, text="""Duration(in int): N or N-N""", font=('Arial',11),bg=light_blue).place(x=25,y=755)
info_readm22= Label(root, text="""Data Visualization""", font=('Arial',14),bg=light_blue).place(x=25,y=775)
info_readm23= Label(root, text="""It generates visual representations of the """, font=('Arial',11),bg=light_blue).place(x=25,y=799)
info_readm24= Label(root, text="""dataset for insights and presentations.""", font=('Arial',11),bg=light_blue).place(x=25,y=819) 
info_readm25= Label(root, text="""Format for line graph input filters:""", font=('Arial',11,"bold"),bg=light_blue).place(x=25,y=839)
info_readm26= Label(root, text="""YYYY/MM-YYYY/MM""", font=('Arial',11),bg=light_blue).place(x=25,y=859)

currentExport_button = Button(root, text="Download",bg=white,command=download_graph)
#currentExport_button.place(x=1317,y=262,height=20)

root.mainloop()