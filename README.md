# NumPy Data Analysis Practicals

## About the Project
https://drive.google.com/drive/folders/1BJJlTKBiqiW3R_BMfFzuzgQv88yggaJw?usp=sharing
This repository contains three Python practical programs developed using the NumPy library.

The programs demonstrate how NumPy arrays and mathematical operations can be used for basic data analysis.

## Technologies Used

- Python
- NumPy
- CSV (Comma Separated Values)
- IDLE / Python IDE

## Programs Included

### Program 1: Student Marks Analysis
- Create a 4×4 NumPy array.
- Calculate the average marks for each subject.
- Identify the subject with the highest average marks.
- Subjects: Math, Science, English and History.

### Program 2: Product Sales Analysis
- Create a 3×3 NumPy array.
- Calculate the average price of all products sold.
- Use the NumPy mean() function.

### Program 3: House Price Analysis
- Import house information from a CSV file.
- Filter houses having more than four bedrooms.
- Calculate the average sale price using NumPy.

## Dataset

The third program uses `house_data.csv`.

| Bedrooms | Square Feet | Sale Price |
|---|---|---|
| 3 | 1200 | 200000 |
| 5 | 1800 | 350000 |
| 4 | 1500 | 250000 |
| 6 | 2200 | 450000 |
| 5 | 2000 | 400000 |

## Installation

Install NumPy using:

```bash
pip install numpy
```

Alternatively, install the requirements:

```bash
pip install -r requirements.txt
```

## How to Run

Run each Python program separately:

```bash
python 1st.py
```

```bash
python 2nd.py
```

```bash
python 3rd.py
```

Make sure `house_data.csv` is in the same folder as `3rd.py`.

## Expected Results

| Program | Expected Result |
|---|---|
| Student Marks | Science has the highest average of 87.5 |
| Product Sales | Average price is 250.0 |
| House Price | Average sale price is 400000.0 |

## NumPy Functions Used

- `np.array()` – Creates NumPy arrays.
- `np.mean()` – Calculates average.
- `np.argmax()` – Finds the index of the maximum value.
- `np.genfromtxt()` – Reads CSV data.

## Learning Outcomes

- Understanding NumPy arrays.
- Performing mathematical operations.
- Calculating averages.
- Filtering data using conditions.
- Reading CSV files using NumPy.
- Performing basic data analysis.

## Author

Developed as part of Python and NumPy practical exercises.
