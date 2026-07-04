# Advanced Network Scanner

A multithreaded network scanner built with Python and Streamlit.

## Features

- Multithreaded Port Scanning
- Service Detection
- IP Resolution
- Downloadable Reports
- Scan History
- Open Ports Counter
- Streamlit Dashboard
- Scan Time Measurement

## Technologies Used

- Python
- Streamlit
- Socket Programming
- ThreadPoolExecutor
- Pandas

## Installation

Clone the repository:

```bash
git clone <your-github-repo-url>
cd network_scanner
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python -m streamlit run app.py
```

Enter:
- Target Domain/IP
- Start Port
- End Port

Click **Start Scan** to begin scanning.

## Project Structure

```text
network_scanner/
│
├── app.py
├── scanner.py
├── requirements.txt
├── README.md
├── reports/
└── venv/
```

## Example Output

- Resolved IP Address
- Open Ports
- Service Detection
- Scan Duration
- Downloadable Report

## Author

Manthan Sanath Rao