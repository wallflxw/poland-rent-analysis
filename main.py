#DATASET LINK https://www.kaggle.com/api/v1/datasets/download/krzysztofjamroz/apartment-prices-in-poland
import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

# CONSTANTS
CSV_DIR = "data/*.csv"
OUT_DIR = "output"
MIN_AREA_CHECK = 20
MONTHS = [
    "January", "February", "March", "April", "May", "June", 
    "July", "August", "September", "October", "November", "December"
]

INFO, ERROR = range(2)

def log(message: str, lvl=-1):
    GREEN = '\033[96m'
    HEADER = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    if lvl == INFO:
        print(HEADER + message + ENDC)
    elif lvl == ERROR:
        print(RED + message + ENDC)
    else:
        print(GREEN + message + ENDC)

def load_data(csv_dir: str) -> pd.DataFrame:
    log(f"Viewing directory {csv_dir}:", INFO)
    file_paths = glob.glob(csv_dir)
    data = []
    for file in file_paths:
        df = pd.read_csv(file)
        month_number = int(os.path.basename(file)[-6:-4])
        df['month_num'] = month_number
        df['price_per_m2'] = df['price'] / df['squareMeters']
        data.append(df)
    df = pd.concat(data, ignore_index=True)
    # df.to_csv("output/rent_pl-2024y-1m-6m.csv", index=False)
    log(f" Total columns: {len(df.columns)}")
    log(f" Total rows: {len(df)}")
    return df

def clean_data(df: pd.DataFrame, min_area: int = MIN_AREA_CHECK) -> pd.DataFrame:
    #DUPLICATES
    log("Duplicate analysis:", INFO)
    cols_to_check = list(df.columns)[1:] # all columns without 'id'
    duplicates_count = df.duplicated(subset=cols_to_check).sum()
    log(f" Found {duplicates_count} duplicates")
    df = df.drop_duplicates(subset=cols_to_check)
    log(f" Removed {duplicates_count} duplicates")
    log(f" Total rows after cleaning: {len(df)}")
    #FILTERING
    log(f"Start filtering (price > 0 & area > {MIN_AREA_CHECK}m2):", INFO)
    count_before = len(df)
    df = df[(df['price'] > 0) & (df['squareMeters'] >= MIN_AREA_CHECK)]
    count_after = len(df)
    log(f" Removed {count_before-count_after} rows.")
    return df

def get_top_cities(df: pd.DataFrame) -> pd.Series:
    return (
        df.groupby('city')['price_per_m2']
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

def get_monthly_trend(df: pd.DataFrame) -> pd.Series:
    return (
        df.groupby('month_num')['price_per_m2']
        .mean()
        .sort_index()
    )
 
def get_build_year_trend(df: pd.DataFrame) -> pd.Series:
    min_build_year = 1950
    log(f"Start filtering (buildYear > {min_build_year}):", INFO)
    count_before = len(df)
    df = df[(df['buildYear'] > min_build_year)]
    count_after = len(df)
    log(f" Removed {count_before-count_after} rows.")
    return (
        df.groupby('buildYear')['price_per_m2']
        .mean()
        .sort_index()
    )

def plot_top_cities(ax, top_cities: pd.Series):
    bars = ax.barh(top_cities.index, top_cities.values, color='steelblue', edgecolor='white')
    ax.set_title('Top 10 cities by price per m2')
    ax.set_xlabel('Average price per m2')
    ax.bar_label(bars, fmt=lambda x: f' {x:.2f} PLN')
    ax.spines[['top', 'right']].set_visible(False)

def plot_monthly_trend(ax, monthly: pd.Series):
    x_labels = [MONTHS[x-1] for x in monthly.index]

    ax.plot(x_labels, monthly.values, marker='o', color='steelblue', linewidth=2)
    ax.fill_between(x_labels, monthly.values, alpha=0.1, color='steelblue')
 
    for i in range(monthly.size): # monthly.values[i] = price
        ax.annotate(
            f"{monthly.values[i]:.2f} PLN",
            xy=(x_labels[i], monthly.values[i]),
            xytext=(0, 8),
            textcoords='offset points',
            ha='center',
            fontsize=8
        )
 
    ax.set_title('Average price per m2 trend by month')
    ax.set_ylabel('Average price per m2')
    ax.set_ylim(bottom=monthly.min() * 0.95)
    ax.spines[['top', 'right']].set_visible(False)

def plot_build_year_trend(ax, build_year: pd.Series):
    ax.plot(build_year, marker='o')
    ax.set_xlabel('Build Year')
    ax.set_ylabel('Price per m2')
    x_ticks = [x for x in build_year.index if x % 4 == 0]
    ax.set_xticks(x_ticks)
    ax.tick_params(axis='x', rotation=45)

def save_and_show_chart(filename: str):
    plt.tight_layout()
    save_path = os.path.join(OUT_DIR, filename)
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()
    log(f"Saved: {save_path}", INFO)

def save_charts(df: pd.DataFrame):
    top_cities = get_top_cities(df)
    monthly_trend = get_monthly_trend(df)
    build_year_trend = get_build_year_trend(df)
    
    plt.style.use('dark_background')
    plt.rcParams['font.family'] = 'monospace'

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('Poland Rent Price Analysis')
 
    plot_top_cities(axes[0], top_cities)
    plot_monthly_trend(axes[1], monthly_trend)
    save_and_show_chart('PL_rent_city_price') # call plt.show() for the above plt

    fig, ax = plt.subplots(figsize=(16,8))
    fig.suptitle('Poland Price_per_m2 by Build Year')

    plot_build_year_trend(ax, build_year_trend)
    save_and_show_chart('PL_rent_yearBuild')


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    log(f"Folder for output: `{OUT_DIR}`", INFO)
 
    df = load_data(CSV_DIR)
    df = clean_data(df)
    save_charts(df)

# log(f"Avg Price by rooms count:", INFO)
# price_per_rooms = df.groupby(['rooms', 'month'])['price'].mean()
# for (num_rooms, month), price in price_per_rooms.items():
#     log(f" {num_rooms:.0f} - {price:.0f} PLN")
