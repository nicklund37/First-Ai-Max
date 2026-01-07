# KYC Risk Assessment Tool

A professional Command Line Interface (CLI) tool for automating KYC (Know Your Customer) risk assessments. This tool helps compliance officers efficiently screen customers and identify potential risks.

## Features

-   **Automated Risk Logic**: Automatically checks for high-risk countries and suspicious income-to-occupation ratios.
-   **Interactive CLI**: Easy-to-use terminal interface for data entry.
-   **Professional Reporting**: Generates a structured risk report with clear flags for Red Flags, Compliance Checks, and Investigation Questions.
-   **PDF Export**: Saves the final report as a professional PDF document.
-   **Visual Red Flags**: Uses color-coded output (Red/Green/Yellow) to highlight critical information.

## Installation

1.  **Clone the repository** (if you haven't already).
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the tool from your terminal:

```bash
python kyc_tool.py
```

Follow the on-screen prompts to enter customer details:
-   **Name**: Full name of the customer.
-   **Country**: Country of residence/business.
-   **Occupation**: Job title.
-   **Annual Income**: In USD.

The tool will display the assessment on screen and offer to save a PDF report.

## Risk Logic

-   **High Risk Countries**: Flags countries monitored by FATF (e.g., Iran, North Korea, Syria).
-   **Income Discrepancy**: Flags unusual wealth for specific occupations (e.g., a "Student" with $1M income).
-   **High Net Worth**: Prompts for Enhanced Due Diligence (EDD) for incomes > $1M.

## Disclaimer

This tool is for demonstration and educational purposes only. It is not a substitute for professional legal or compliance advice.
