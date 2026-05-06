import pandas as pd
import matplotlib.pyplot as plt

def read_json_to_dataframe(input_file):
    """Reads a JSON file and converts it to a pandas DataFrame."""
    print(f'Reading data from {input_file.name} and writing cleaned data to {output_file.name}')
    # read in the data, convert date column to datetime, and drop rows with missing duration or date
    eva_df = pd.read_json(input_file, convert_dates=['date'], encoding='ascii')
    eva_df['eva'] = eva_df['eva'].astype(float)
    eva_df.dropna(axis=0, subset=['duration', 'date'], inplace=True)
    return eva_df

def write_dataframe_to_csv(df, output_file):
    """Writes a pandas DataFrame to a CSV file, sorted by date, and calculates cumulative time spent in space."""
    print(f'Calculating cumulative time spent in space and creating graph at {graph_file}')
    df.to_csv(output_file, index=False, encoding='utf-8')
    
print("--START--")

input_file = open('./eva-data.json', 'r', encoding='ascii') 
output_file = open('./eva-data.csv', 'w', encoding='utf-8')
graph_file = './cumulative_eva_graph.png'

# read the data from the JSON file, clean it, and write it to a new CSV file
eva_data = read_json_to_dataframe(input_file)

# write the cleaned data to a new CSV file, sort by date, and calculate cumulative time spent in space
write_dataframe_to_csv(eva_data, output_file)

# sort the data by date, calculate duration in hours, and calculate cumulative time spent in space
eva_data.sort_values('date', inplace=True)
eva_data['duration_hours'] = eva_data['duration'].str.split(":").apply(lambda x: int(x[0]) + int(x[1])/60)
eva_data['cumulative_time'] = eva_data['duration_hours'].cumsum()

# create a line graph of cumulative time spent in space over time

def plot_graph(eva_data, graph_file):
    """Plots a graph of cumulative time spent in space over time and saves it to a file."""
    print('Creating graph of cumulative time spent in space over time')
    plt.plot(eva_data['date'], eva_data['cumulative_time'], 'ko-')
    plt.xlabel('Year')
    plt.ylabel('Total time spent in space to date (hours)')
    plt.tight_layout()
    plt.savefig(graph_file)
    plt.show()

plot_graph(eva_data, graph_file)