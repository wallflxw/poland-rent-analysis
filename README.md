# 📊 Poland Rent Price Analysis
A Python-based project to analyze rental property prices in Poland. The script processes data, calculates the average price per square meter, and visualizes the results.  
Data source: [Kaggle.com](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland)

## Features
* Data processing and cleaning using **Pandas**.
* Generating rental price charts by city using **Matplotlib**.
* Generating rental price charts by build year using **Matplotlib**.
* Automatic export of results into `.png` format.

## Requirements
To run this script, you need Python 3.x:
```cmd
pip install -r requirements.txt
```
For latest Python for Windows:
```cmd
py -m pip install -r requirements.txt
```

## Setup and Configuration
Before running the script:  
**Data path**: Change ```CSV_DIR``` to your folder containing .csv files (e.g., example/*.csv)  
**Output path**: Change ```OUT_DIR``` to the folder where to save the .png files

Once configured, run the script
```py main.py```

## Output
After a successful run, you will find two files in your OUT_DIR folder  
Example:  
![chart_example](https://i.ibb.co/TqhR3qT9/PL-rent-year-Build.png)