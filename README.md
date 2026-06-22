# Phonebook Management System

A simple phonebook management system built with Python and MySQL.

## Features

- Add contacts
- Search contacts
- Show all contacts
- Input validation
- MySQL database integration

## Requirements

Install the required package:

```bash
pip install mysql-connector-python
```

Or:

```bash
pip install -r requirements.txt
```

## MySQL Setup

Make sure MySQL Server is installed and running on your system.

Update the connection settings in the source code before running the program:

```python
host="localhost"
user="root"
password="YOUR_PASSWORD"
```

The application will automatically create:

- Database: `phonebook_db`
- Table: `contacts`

if they do not already exist.

## Run

```bash
python phonebook.py
```

## Technologies Used

- Python
- MySQL
- mysql-connector-python