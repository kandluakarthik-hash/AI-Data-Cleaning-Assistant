# AI Data Cleaning Assistant

## Project Overview
The AI Data Cleaning Assistant is a Python-based application that helps users clean messy datasets automatically. It provides a simple web interface where users can upload CSV files, inspect data quality, detect outliers, and download cleaned datasets.

## Features
- Upload CSV datasets.
- Preview original datasets.
- Identify missing values.
- Detect duplicate records.
- Identify invalid dates.
- Detect numerical outliers using the IQR method.
- Handle missing numerical values using the median.
- Handle missing categorical values using the mode.
- Remove duplicate records.
- Display cleaned datasets.
- Download cleaned data as a CSV file.

## Technologies Used
- Python
- Pandas
- NumPy
- Streamlit
- Matplotlib
- Seaborn
- Jupyter Notebook

## Project Structure

```text
AI-Data-Cleaning-Assistant/
│
├── data/
├── output/
├── Day_1_Research_and_Planning.ipynb
├── Day_2_Data_Loading_and_Assessment.ipynb
├── Day_3_Missing_Value_Handling.ipynb
├── Day_4_Outlier_Detection_and_Handling.ipynb
├── Day_5_Data_Type_Validation_and_Reports.ipynb
├── Day_6_Testing_and_Bonus_Features.ipynb
├── app.py
├── cleaned_dataset.csv
├── cleaning_report.csv
├── AI_Data_Cleaning_Assistant_Project_Report.docx
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install pandas numpy streamlit matplotlib seaborn
```

## How to Run the Application

1. Open Anaconda Prompt.
2. Navigate to the project folder:

```bash
cd C:\Users\Kandl\AI-Data-Cleaning-Assistant
```

3. Run the Streamlit application:

```bash
python -m streamlit run app.py
```

4. Open the local URL displayed in the terminal.
5. Upload a CSV file and click **Clean Dataset**.
6. Download the cleaned CSV file.

## Project Testing
The project was tested using a sample dataset containing:
- Missing values
- Duplicate records
- Invalid dates
- Extreme numerical values

## Expected Output
The application displays the original dataset, data quality information, outlier detection results, and cleaned

## 🎥 Project Demo Video

Watch the AI Data Cleaning Assistant project demonstration:

[▶️ Click here to watch the Project Demo on YouTube](https://youtu.be/O4P6RE3esQg)
