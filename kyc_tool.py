import sys
import time
import datetime
from fpdf import FPDF
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

# --- Configuration & Data ---
HIGH_RISK_COUNTRIES = [
    "IRAN", "NORTH KOREA", "SYRIA", "RUSSIA", "CUBA", "MYANMAR", "AFGHANISTAN"
]

# Occupation : Max Expected Income (approximate logic for demonstration)
SUSPICIOUS_OCCUPATION_THRESHOLDS = {
    "STUDENT": 20000,
    "UNEMPLOYED": 10000,
    "INTERN": 30000,
    "ENTRY LEVEL": 50000
}

class KYCReport:
    def __init__(self, name, country, occupation, income):
        self.name = name
        self.country = country.strip().upper()
        self.occupation = occupation.strip().upper()
        self.income = income
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.red_flags = []
        self.checks_passed = []
        self.investigation_questions = []

    def assess_risk(self):
        # 1. Country Check
        if self.country in HIGH_RISK_COUNTRIES:
            self.red_flags.append(f"High Risk Country Detected: {self.country}")
            self.investigation_questions.append(f"What is the nature of business in {self.country}?")
        else:
            self.checks_passed.append(f"Country Check Passed: {self.country}")

        # 2. Occupation vs Income Check
        threshold = SUSPICIOUS_OCCUPATION_THRESHOLDS.get(self.occupation)
        if threshold and self.income > (threshold * 5): # 5x threshold triggers suspicion
             self.red_flags.append(f"Suspicious Income for Occupation: {self.occupation} (${self.income:,.2f})")
             self.investigation_questions.append("Verify source of wealth/funds.")
        else:
             self.checks_passed.append("Source of Wealth Check Passed")

        # 3. High Value Check (General)
        if self.income > 1000000:
             self.investigation_questions.append("Enhanced Due Diligence (EDD) required for High Net Worth Individual.")

    def print_report(self):
        print(f"\n{Style.BRIGHT}{Fore.CYAN}{'='*40}")
        print(f"{Fore.CYAN}       KYC RISK ASSESSMENT REPORT       ")
        print(f"{Fore.CYAN}{'='*40}{Style.RESET_ALL}")
        print(f"Client: {self.name}")
        print(f"Date:   {self.timestamp}")
        print("-" * 40)

        if self.red_flags:
            print(f"\n{Fore.RED}[!] RED FLAGS IDENTIFIED:")
            for flag in self.red_flags:
                print(f"    - {flag}")
        else:
            print(f"\n{Fore.GREEN}[✓] NO RED FLAGS DETECTED")

        print(f"\n{Fore.GREEN}[✓] COMPLIANCE CHECKS PASSED:")
        for check in self.checks_passed:
            print(f"    - {check}")

        if self.investigation_questions:
            print(f"\n{Fore.YELLOW}[?] INVESTIGATION QUESTIONS FOR CLIENT:")
            for q in self.investigation_questions:
                print(f"    - {q}")

        print(f"\n{Fore.CYAN}{'='*40}\n")

    def export_pdf(self):
        filename = f"KYC_Report_{self.name.replace(' ', '_')}.pdf"
        pdf = FPDF()
        pdf.add_page()
        
        # Header
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, "KYC Risk Assessment Report", ln=True, align="C")
        pdf.ln(10)

        # Client Info
        pdf.set_font("Arial", "", 12)
        pdf.cell(0, 10, f"Client Name: {self.name}", ln=True)
        pdf.cell(0, 10, f"Country: {self.country}", ln=True)
        pdf.cell(0, 10, f"Occupation: {self.occupation}", ln=True)
        pdf.cell(0, 10, f"Report Date: {self.timestamp}", ln=True)
        pdf.ln(10)

        # Red Flags
        if self.red_flags:
            pdf.set_text_color(255, 0, 0) # Red
            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 10, "[!] RED FLAGS IDENTIFIED:", ln=True)
            pdf.set_font("Arial", "", 12)
            for flag in self.red_flags:
                pdf.cell(0, 10, f" - {flag}", ln=True)
            pdf.ln(5)
        
        # Passed Checks
        pdf.set_text_color(0, 128, 0) # Green
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "[OK] COMPLIANCE CHECKS PASSED:", ln=True)
        pdf.set_font("Arial", "", 12)
        for check in self.checks_passed:
            pdf.cell(0, 10, f" - {check}", ln=True)
        pdf.ln(5)

        # Questions
        if self.investigation_questions:
            pdf.set_text_color(200, 150, 0) # Orange/Dark Yellowish
            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 10, "[?] INVESTIGATION QUESTIONS:", ln=True)
            pdf.set_font("Arial", "", 12)
            for q in self.investigation_questions:
                pdf.cell(0, 10, f" - {q}", ln=True)

        pdf.output(filename)
        print(f"{Fore.BLUE}Report saved successfully as: {filename}")

def get_valid_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print(f"{Fore.RED}Please enter a positive number.")
                continue
            return value
        except ValueError:
            print(f"{Fore.RED}Invalid input. Please enter a numeric value.")

def main():
    print(f"{Style.BRIGHT}{Fore.BLUE}--- AUTOMATED KYC RISK ASSESSMENT TOOL ---\n")
    
    try:
        name = input("Enter Customer Name: ").strip()
        while not name:
            print(f"{Fore.RED}Name cannot be empty.")
            name = input("Enter Customer Name: ").strip()

        country = input("Enter Customer Country: ").strip()
        occupation = input("Enter Customer Occupation: ").strip()
        income = get_valid_number("Enter Annual Income (USD): ")

        report = KYCReport(name, country, occupation, income)
        
        print(f"\n{Fore.YELLOW}Analyzing data...{Style.RESET_ALL}")
        time.sleep(1) # Simulate processing time

        report.assess_risk()
        report.print_report()

        export = input("Export report to PDF? (y/n): ").lower().strip()
        if export == 'y':
            report.export_pdf()
        
        print(f"\n{Fore.GREEN}Assessment Complete. Exiting tool.")

    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Operation cancelled by user.")
        sys.exit()

if __name__ == "__main__":
    main()
