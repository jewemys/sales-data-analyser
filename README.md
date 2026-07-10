# Sales Data Analyser

A Python project that reads sales data from a CSV file, analyses the data, and generates a report containing useful business statistics such as total revenue, product performance, category sales, and customer spending.

This project was built to strengthen core Python skills including file handling, dictionaries, functions, and data processing.

---

## Features

- Loads and parses sales data from a CSV file
- Calculates total revenue
- Identifies the highest-performing product
- Calculates revenue by category
- Calculates customer spending
- Generates a formatted sales report (`report.txt`)

---

## Project Structure

```
sales-data-analyser/
│
├── sales.csv
├── sales_analyser.py
├── report.txt
├── README.md
└── .gitignore
```

---

## Dataset Format

The project expects a CSV file in the following format:

```csv
name,product,category,price,quantity
Jeremy,Laptop,Electronics,1200,1
Alice,Phone,Electronics,800,2
David,Chair,Furniture,150,4
...
```

---

## Example Output

```
SALES REPORT
============

Total Revenue:
5550

Top Product:
Phone ($1600)

Sales By Category:
Electronics: $4350
Furniture: $1200

Customer Spending:
Jeremy: $1200
Alice: $1600
David: $600
Sarah: $300
Tom: $800
Jake: $750
Emma: $300
```

---

## Concepts Demonstrated

This project demonstrates the use of:

- Python functions
- Dictionaries
- Lists
- File handling
- CSV parsing
- Data aggregation
- Report generation
- Basic data analysis techniques

---

## How to Run

1. Clone the repository.

```bash
git clone https://github.com/jewemys/sales-data-analyser.git
```

2. Navigate to the project folder.

```bash
cd sales-data-analyser
```

3. Run the program.

```bash
python sales_analyser.py
```

The program will read the dataset and generate a `report.txt` file containing the analysis.

---

## Future Improvements

Possible future enhancements include:

- Support for larger datasets
- Improved CSV validation and error handling
- Interactive command-line interface
- Data visualisation using Matplotlib
- Export reports to CSV or PDF
- Analysis using Pandas

---

## Author

Created by Jeremy as part of a Python portfolio while learning data analysis and machine learning fundamentals.