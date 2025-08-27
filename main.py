import pandas as pd

def slist_by_type(typ,data):
    list = data[data['type'].str.lower() == typ.lower()][['type','song','artist','year','gender','duration','language','source','date','difficulty','specialbooks']]
    list.index = range(len(list))
    return list  

def slist_by_source(s,data):
    list = data[data['source'].str.lower() == s.lower()][['source','song','artist','year','gender','type','duration','language','source','date','difficulty','specialbooks']]
    list.index = range(len(list))
    return list  

def slist_by_gender(sex,data):
    list = data[data['gender'].str.lower() == sex.lower()][['gender','song','artist','year','type','duration','language','source','date','difficulty','specialbooks']]
    list.index = range(len(list))
    return list  
 
def slist_by_language(lang,data):
    list = data[data['language'].str.lower() == lang.lower()][['language','song','artist','year','type','gender','duration','source','date','difficulty','specialbooks']]
    list.index = range(len(list))
    return list

def slist_by_year(y,data):
    not_exist,list = [],[]
    error_info=''
    try:
        if len(y) == 4: # dividing the user in input in 2 category single year and the range of year
            int_y = int(y)
            if min(data.year.values)<= int_y <= max(data.year.values): # checking whether the year exist in the overall range
                if int_y in data.year.values:
                    list.append(int_y)
                else:
                    not_exist.append(int_y)
            else:
                error_info = str(f"Invalid Year range! Available range is from {min(data.year.values)} to {max(data.year.values)}")  
            if len(list) == 0:
                    error_info = str(f"No Data found within the given Year Range")     
        elif 9 <= len(y) <= 12:
            start_end_year = y.replace(" ","")#converting string to the start and end date range 
            start_end_year = start_end_year.split('-')
            if len(start_end_year)==2:
                start = int(start_end_year[0])
                end = int(start_end_year[1])
                if start >= min(data.year.values) and end <= max(data.year.values): # checking whether the year exist in the overall range
                    while start <= end:
                        if start in data.year.values:
                            list.append(start)
                        else:
                            not_exist.append(start) # collecting all the year's where we dont have any data
                        start +=1 
                else:
                    error_info = str(f"Invalid year range! Available range is from {min(data.year.values)} to {max(data.year.values)}")
                if len(list) == 0:
                    error_info = str(f"No Data found within the given Year Range")  
            else:
                error_info = str(f"Year should be either YYYY or YYYY - YYYY")
        else:
            error_info = str("Incorrect input format, please follow the given format")
        u_list = data[data["year"].isin(list)]
        u_list = u_list.sort_values(by="year")
        u_list.index = range(len(u_list))
        u_list= pd.DataFrame(u_list)
        u_list= pd.DataFrame(u_list)
    except ValueError as e:
        u_list = pd.DataFrame()
        error_info = e
    return (u_list,error_info)

def slist_by_duration(dur,data):
    error_info=''
    list = []
    try:
        data['minutes'] = pd.to_timedelta(data['duration']).dt.total_seconds() / 60 # Convert 'duration' to total minutes and store as a new column
        rounded_duration = data['minutes'].round(0)  # Round minutes to whole numbers
        if len(dur) <= 2:  
            dur = int(dur)
            if min(rounded_duration) <= dur <= max(rounded_duration):
                if dur in rounded_duration.values:
                    if dur in rounded_duration:
                        list.append(dur)
            else:
                error_info = str(f"Invalid duration range! Available range is from {min(rounded_duration)} to {max(rounded_duration)} minutes.")

        elif 3 <= len(dur) <= 6:  # Range input, e.g., "N-N" Split input into start and end duration values
            start_end_duration = dur.replace(" ", "").split('-')
            if len(start_end_duration)==2:
                start = float(start_end_duration[0])
                end = float(start_end_duration[1])
                if start >= min(rounded_duration) and end <= max(rounded_duration):
                    while start <= end:
                        if start in rounded_duration.values:
                            list.append(start)
                            start += 1  # Increment to the next minute according to the range
                else:
                    error_info = str(f"Invalid duration range! Available range is from {min(rounded_duration)} to {max(rounded_duration)}")
            else:
                error_info = str(f"Duration should be either N or N - N, where N = Integer ")
        else:
            error_info = str("Incorrect input format, please follow the given format")
        data = data.drop(columns="minutes")
        u_list = data[rounded_duration.isin(list)]
        u_list = u_list.sort_values(by="duration")
        u_list.index = range(len(u_list))
        u_list= pd.DataFrame(u_list)
        
    except ValueError as e:
        u_list = pd.DataFrame()
        error_info = e
    return (u_list,error_info)

def slist_by_difficulty(d,data):
    error_info,list='',[]
    try:
        rounded_difficulty = data.difficulty.round()
        if len(d) <= 2: # dividing the user in input in 2 category N and the range of difficutly N-N
            float_d = float(d)
            if min(rounded_difficulty) <= float_d <= max(rounded_difficulty): # checking whether the difficulty exist in the overall range
                if float_d in rounded_difficulty:
                    list.append(float_d)
            else:
                error_info =str(f"Invalid difficulty range! Available range is from {min(rounded_difficulty)} to {max(rounded_difficulty)}")         
        elif 3 <= len(d) <= 6:
            start_end_diff = d.replace(" ","")#converting string to the start and end date range
            start_end_diff = start_end_diff.split('-')
            if len(start_end_diff)==2:
                start = float(start_end_diff[0])
                end = float(start_end_diff[1])
                if start >= min(rounded_difficulty) and end <= max(rounded_difficulty): # checking whether the difficulty exist in the overall range
                    while start <= end:
                        if start in rounded_difficulty:
                            list.append(start)
                            
                        start +=1
                else:
                    error_info =str(f"Invalid difficulty range! Available range is from {min(rounded_difficulty)} to {max(rounded_difficulty)}")  
            else:
                error_info = str(f"Difficulty should be either N or N - N, where N = Integer ")   
        else:
            error_info =str("Incorrect input format, please follow the given format")
        u_list = data[rounded_difficulty.isin(list)]
        u_list = u_list.sort_values(by="difficulty")
        u_list.index = range(len(u_list))
        u_list= pd.DataFrame(u_list)
        u_list= pd.DataFrame(u_list)
        
    except ValueError as e:
        u_list = pd.DataFrame()
        error_info = e
    return (u_list,error_info)
    
''' Filters Required for Graphs '''  
 
def difficulty_range(data):
    sorted_range = {}
    update_list_of_range = []
    list_of_range = data.difficulty.sort_values() #sorting values
    list_of_range = [x for x in list_of_range if x >= 0] # after cleaning its 214
    max_value = int(max(list_of_range)) # converitng the 5.078 to 5 as a max value
    start = 0
    end = 1
    while start <= max_value:
        for r in list_of_range:
            if start <= r <= end:# collecting all the values between start to end  which is 0 to 1 
                if start in sorted_range:
                    sorted_range[start].append(r)
                else:
                    sorted_range[start] = [r] 
        # collecting the iterated data which dont need to be iterated in next set of loop
        # it will delete all the iterated data which is stored in dictionary as a range, so after every 
        # iteration the list_of_range will become smaller so that the data which is sorted it wont iterate again.
                update_list_of_range.append(r) 
            elif update_list_of_range == True:
                for item in update_list_of_range:
                    list_of_range.remove(item)  
                else:
                    break
        start +=1
        end += 1 # this end will help us to take the all the values which is greater than our max value ~5. 
    return sorted_range   
    
def filter_type(data):
    type = set(data.type)
    exclude = ['',' ', 'nan', 'none']
    count = {k:0 for k in type if k not in exclude}
    for t in data.type:
        if t in count:
            count[t] += 1
    return count    
    
def gender(data):
    genders = set(data.gender.str.lower())
    count = {k:0 for k in genders} #key = gender , value = counter
    for g in data.gender.str.lower():
        if g in count:
            count[g] += 1
    return count
    
def language(data):
    languages = set(data.language)
    exclude = ['',' ', 'none']
    count = {k:0 for k in languages if k not in exclude}
    for l in data.language:
        if l in count:
            count[l] += 1
    return count
    
def source(data):
    count = {k:0 for k in data.source}
    for s in data.source:
        if s in count:
            count[s]+=1
    return count
 
def duration_range(data):
    sorted_range = {}
    # Convert 'duration' to total minutes and store as a new column
    data['minutes'] = pd.to_timedelta(data['duration']).dt.total_seconds() / 60
    rounded_duration = data['minutes'].round(0).sort_values()  # Round minutes to whole numbers and sort them    
    max_value = max(rounded_duration)
    start = min(rounded_duration)
    end = start + 0.5
    while start <= max_value:
        for r in rounded_duration:
            if start <= r <= end:
                if start in sorted_range:
                    sorted_range[r] += 1
                else:
                    sorted_range[r] = 1
        start +=0.5
        end = start + 0.5      
    return sorted_range
       
def year_range(data):
    sorted_range = {}
    update_list_of_range = []
    list_of_range = data.year.sort_values() #sorting values
    list_of_range = [x for x in list_of_range if x > 0] # after cleaning its 214
    max_value = max(list_of_range)
    start = int(list_of_range[0])
    end = start + 10 
    while start <= max_value:
        for r in list_of_range:
            if start <= r <= end:# collecting all the values between start to end  which is 0 to 1 
                if start in sorted_range:
                    sorted_range[start].append(r)
                else:
                    sorted_range[start] = [r] 
        # collecting the iterated data which dont need to be iterated in next set of loop
        # it will delete all the iterated data which is stored in dictionary as a range, so after every 
        # iteration the list_of_range will become smaller so that the data which is sorted it wont iterate again.
                update_list_of_range.append(r) 
            elif update_list_of_range == True:
                for item in update_list_of_range:
                    list_of_range.remove(item)  
                else:
                    break
        start +=10
        end = start + 10               
    return sorted_range   
  
def merge_playdb_tabdb(y,playdb,u_data): # Adjust this list to match relevant columns
    tuesday_summary = pd.DataFrame()
    error_info = ''
    non_date_columns = playdb.columns[:2]
    merged_df = pd.DataFrame()
    date_columns = pd.to_datetime(playdb.columns[2:])
    playdb.columns = list(non_date_columns) + list(sorted(date_columns.strftime('%Y-%m-%d')))  # Temporarily update column names for sorting
    try:
        if 'Total' in playdb.columns :
            playdb = playdb.drop(columns=['Total'])
        elif 'Total' in u_data.columns:
            u_data = u_data.drop(columns=['Total']) 
        if 7 <= len(y) <= 17:  
            start_end_duration = y.replace(" ", "").split('-')
            if len(start_end_duration) == 2:
                start = pd.to_datetime(start_end_duration[0], format='%Y/%m')
                end = pd.to_datetime(start_end_duration[1], format='%Y/%m')
                play_col = pd.to_datetime(playdb.columns[2:], format='%Y-%m-%d')
                min_date = min(play_col) 
                max_date = max(play_col)
                if min_date <= start and max_date >= end:
                    date_list = [col for col in play_col if start <= col <= end]
                    date_list = pd.to_datetime(date_list, format='%Y%m%d')
                    selected_columns = list(non_date_columns) + list(date_list.strftime('%Y-%m-%d'))
                    playdb[selected_columns[2:]] = playdb[selected_columns[2:]].map(lambda x: 1 if x > 1 else x)
                    playdb['Total'] = playdb[selected_columns[2:]].sum(axis=1)
                    merged_df = pd.merge(u_data, playdb[['song', 'Total']], on='song', how='right')
                    u_data['Total'] = merged_df['Total']
                    playdb.columns = pd.to_datetime(playdb.columns, errors='coerce', format='%Y-%m-%d')
                    playdb = playdb.dropna(axis=1, how='all')
                    date_list = pd.to_datetime(date_list, errors='coerce', format='%Y-%m-%d')
                    tuesday_columns = playdb[date_list]
                    tuesday_totals = tuesday_columns.sum(axis=0)
                    tuesday_summary = pd.DataFrame({
                        'date': pd.to_datetime(tuesday_totals.index),  # Convert to datetime
                        'count': tuesday_totals.values})           # Sum of songs played on each date
                else:
                    error_info = str(f"Invalid duration range! Available range is from {min_date} to {max_date}")
            else:    
                error_info = str("Incorrect input format, please follow the given format")        
        else:
            error_info = str("Incorrect input format, please follow the given format")
    except (KeyError, ValueError):
         error_info = str("Incorrect input format, please follow the given format")
        
    return u_data,tuesday_summary,error_info