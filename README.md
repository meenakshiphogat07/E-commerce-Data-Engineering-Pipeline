**E-commerce Data Engineering Pipeline**

*Project Overview*

This project implements an end-to-end E-commerce Data Engineering Pipeline using Python, PostgreSQL, SQL, and AWS.

It processes the Online Retail dataset, performs data cleaning and transformation, stores processed data in AWS S3, loads the data into PostgreSQL, and performs business analysis using SQL.

*Technologies Used*

- Python
- Pandas
- PostgreSQL
- SQL
- AWS S3
- Boto3
- Git and GitHub

*Project Architecture*

1. Data Ingestion: Read raw retail data from Excel using Python.
2. Data Cleaning: Remove duplicate records and handle missing values.
3. Data Transformation: Calculate revenue and save processed data in Parquet format.
4. AWS Integration: Store raw and processed files in Amazon S3.
5. Database Loading: Load processed data into PostgreSQL.
6. SQL Analysis: Perform business analysis and data quality checks.
7. Logging: Track pipeline execution and errors.

*Dataset*

Online Retail dataset containing customer transactions.

- Original records: 541,909
- Records after cleaning: 535,187
- Records removed: 6,722

*Business Analysis*

SQL analysis includes:

- Sales overview
- Monthly revenue analysis
- Top products and customers
- Country-wise revenue
- Average order value
- Order cancellation analysis
- Product return analysis
- Customer segmentation
- Daily and weekday sales trends
- Product performance analysis
- Data quality checks

*AWS Storage*

Amazon S3 stores:

- Raw dataset
- Processed Parquet dataset

*Project Structure*

```text
E-commerce Data Engineering Pipeline/
├── data/
├── src/
│   ├── ingestion/
│   ├── transformation/
│   ├── aws/
│   ├── validation/
│   ├── db_connection.py
│   ├── create_table.py
│   ├── load_data.py
│   └── logger_config.py
├── sql/
│   └── analysis/
├── logs/
├── .gitignore
└── README.md
```

Key Skills Demonstrated

- Data ingestion and transformation
- Data quality validation
- Python logging and exception handling
- AWS S3 integration
- PostgreSQL database operations
- SQL business analysis
- Git and GitHub project management
