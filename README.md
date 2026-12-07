# Daily Batch E-Commerce Data Pipeline

A hands-on Data Engineering project built using Python, Pandas, MySQL, AWS S3, EC2 and Linux Cron.

## Project Overview

I built this project to understand how data moves from APIs into a data pipeline. I collected e-commerce data from DummyJSON APIs, cleaned and transformed it using Python and Pandas, loaded it into MySQL for analysis, and uploaded pipeline files to Amazon S3.

I also deployed the extraction and transformation workflow on an AWS EC2 Linux instance and automated it using Cron.

## Technologies & Tools Used

### Programming Languages
- Python
- SQL
- Bash (Linux commands and Cron configuration)

### Python Libraries
- Requests – API data extraction
- Pandas – Data cleaning and transformation
- Boto3 – AWS S3 file uploads

### Database
- MySQL
- MySQL Workbench

### AWS Services
- Amazon S3 – Cloud storage
- Amazon EC2 – Running the pipeline
- AWS IAM – Access permissions and roles

### Development & Automation Tools
- Visual Studio Code – Python development
- KiTTY – SSH connection to EC2
- WinSCP – Project file transfer to EC2
- Linux – Server environment
- Cron – Daily pipeline scheduling
- Git – Version control
- GitHub – Source code hosting and documentation

## Architecture

```text
DummyJSON APIs
      |
      v
Python API Extraction
      |
      v
Raw JSON Files
      |
      v
Pandas Data Cleaning
      |
      v
Processed CSV Files
      |
      +--------------------+
      |                    |
      v                    v
   MySQL Database       AWS S3
      |                    ^
      v                    |
  SQL Analytics       EC2 + Linux Cron
                       (Automated workflow)
```

**Note:** MySQL loading and SQL analytics were performed in my local development environment. The EC2 scheduled workflow currently handles API extraction, data cleaning and S3 uploads.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Requests | API data extraction |
| Pandas | Data cleaning and transformation |
| MySQL | Data storage and SQL analysis |
| Boto3 | AWS S3 uploads |
| Amazon S3 | Cloud data storage |
| Amazon EC2 | Running the pipeline |
| Linux Cron | Daily automation |
| Git & GitHub | Version control and project hosting |

## Data Sources

I used the following DummyJSON API endpoints:

- Products: https://dummyjson.com/products
- Users: https://dummyjson.com/users
- Carts: https://dummyjson.com/carts

The API responses were collected using pagination to fetch the available records.

**Records extracted:**

| Dataset | Records |
|---|---:|
| Products | 194 |
| Users | 208 |
| Carts | 208 |
| **Total** | **610** |

*DummyJSON provides mock data. This project collects API snapshots; it does not represent a live e-commerce transaction feed.*

## Project Structure

```text
daily-ecommerce-data-pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── extraction/
│   │   └── api_extraction.py
│   ├── transformation/
│   │   └── data_cleaning.py
│   └── loading/
│       ├── mysql_loader.py
│       └── s3_uploader.py
│
├── sql/
│   ├── create_tables.sql
│   └── analytics.sql
│
├── main.py
├── requirements.txt
└── .gitignore
```

## Implementation

### 1. Project Setup

I created the project structure, configured a Python virtual environment and installed the required libraries.

### 2. API Data Extraction

I used Python Requests to connect to the DummyJSON APIs. I implemented pagination to fetch Products, Users and Carts records and saved the responses as dated JSON files in `data/raw/`.

### 3. Data Cleaning and Transformation

I used Pandas to read the JSON files, handle missing values, remove duplicates, normalize email values and convert numeric columns. The cleaned datasets were saved as CSV files in `data/processed/`.

### 4. MySQL Database Loading

I created the `ecommerce_db` database and its Products, Users and Carts tables. I loaded the cleaned CSV data into MySQL and verified the records.

### 5. SQL Analytics

I wrote SQL queries to analyse product categories, prices, stock levels, user information and cart data. I also used JOIN queries to combine customer and cart information.

### 6. AWS S3 Setup

I created an S3 bucket and configured an IAM Role with the required S3 permissions. I attached the role to my EC2 instance to allow secure access without storing AWS access keys in the project.

### 7. EC2 and Linux Setup

I launched an EC2 Linux instance, connected through KiTTY using SSH and transferred the project files to the instance. I installed the required Python libraries and configured the project environment.

### 8. S3 File Upload

I used Boto3 to upload raw JSON and processed CSV files from the EC2 instance to Amazon S3. I verified the uploaded objects in the S3 bucket.

### 9. Pipeline Automation

I created `main.py` to run the extraction, cleaning and S3 upload scripts in sequence. I configured Linux Cron to execute the pipeline daily at 2:00 AM IST.

### 10. Testing and Validation

I checked API record counts, generated JSON and CSV files, MySQL records, SQL query results, S3 uploads, pipeline logs and Cron configuration. I verified the project workflow after implementation.

### 11. Git and GitHub

I used Git to track the project and publish it on GitHub.

```bash
git init -b main
git add .
git status
git commit -m "Initial commit: Daily Batch E-Commerce Data Pipeline"
git remote add origin <repository-url>
git push -u origin main
```

I also created a `.gitignore` file to exclude unnecessary files such as virtual environments, logs and sensitive credentials.

## Project Screenshots

Screenshots of the implementation and verification steps are available below.

> Add your screenshots to `docs/screenshots/` in the GitHub repository and use these paths after uploading them.

| Step | Screenshot |
|---|---|
| API Extraction | `API-Data-Extraction.png` |
| MySQL Database | `MySQL-Database.png` |
| S3 Upload | `AWS-S3-Bucket.png` |
| EC2 Instance | `AWS-EC2-Instance.png` |
| IAM Role | `IAM-Role.png` |
| Cron Automation | `Linux-Cron-Automation.png` |
| Pipeline Execution | `Pipeline-Execution.png` |

## Challenges I Worked On

During development, I worked through issues such as API pagination, CSV and MySQL column mismatches, EC2 file transfer, AWS permissions and Linux automation. I tested the relevant steps and corrected the issues before completing the workflow.

## Limitations and Future Improvements

**Current limitations:**
- DummyJSON provides mock data rather than real business transactions.
- MySQL loading and SQL analytics are not part of the EC2 scheduled workflow.
- The EC2 instance must be running for the Cron job to execute.

**Possible future improvements:**
- Integrate MySQL with the cloud pipeline.
- Add data quality checks and error notifications.
- Store historical snapshots more efficiently.
- Explore Apache Airflow, AWS Glue and Amazon Redshift.

## What I Learned

Through this project, I gained practical experience with:

- Extracting data from REST APIs using Python.
- Cleaning and transforming data using Pandas.
- Loading data into MySQL and writing SQL analytics queries.
- Working with AWS S3, EC2, IAM and Boto3.
- Using Linux commands and Cron for automation.
- Managing and publishing project code using Git and GitHub.

## Author

**Rohit Ghadage**

GitHub: [@rohitghadage0903](https://github.com/rohitghadage0903)

Project Repository: [Daily Batch E-Commerce Data Pipeline](https://github.com/rohitghadage0903/daily-ecommerce-data-pipeline)
