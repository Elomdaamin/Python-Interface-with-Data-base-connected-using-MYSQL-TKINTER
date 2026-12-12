# Teacher and Manager Registration System

This repository contains two graphical interfaces written in Python and connected to a MySQL database, used to register teachers' and managers' data. I ran the database using **XAMPP**.

## Interfaces

| Interface | Fields | Database table |
|---|---|---|
| Managers | Name, section, contact, gender | `managers` |
| Teachers | Name, subject, contact, gender | `teachers` |

## Features

- Add a new record.
- Show the saved records in a table after each addition.
- Clear all records from a database table.

## Tools and Libraries

| Tool | Purpose |
|---|---|
| `tkinter` | Building the graphical user interface |
| `mysql.connector` | Connecting to the MySQL database and running queries |
| XAMPP | Running the database server and viewing the data in phpMyAdmin |

## Requirements

- Python 3
- XAMPP

## How to Run

1. Open the XAMPP Control Panel and start **Apache** and **MySQL**.
2. Run the database script once. It creates the `my_school` database and the `teachers` and `managers` tables if they don't already exist:

```bash
python database.py
```

3. Run the interface you need:

```bash
python managers.py
python teachers.py
```

Replace the file names above with yours. You can view the saved data in phpMyAdmin at http://localhost/phpmyadmin.

The database script and both interfaces connect to `localhost` as user `root` with an empty password, which is XAMPP's default.
