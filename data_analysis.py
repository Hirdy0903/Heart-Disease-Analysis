import csv
from collections import Counter

def analyze_heart_disease_data(csv_path):
    print(f"Reading CSV from {csv_path}...")
    try:
        with open(csv_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            total_records = 0
            hd_yes = 0
            bmi_high_hd = 0
            smoking_hd = 0
            
            for row in reader:
                total_records += 1
                if row['HeartDisease'] == 'Yes':
                    hd_yes += 1
                    
                    # Basic analysis elements
                    try:
                        if float(row['BMI']) > 30:
                            bmi_high_hd += 1
                    except ValueError:
                        pass
                        
                    if row['Smoking'] == 'Yes':
                        smoking_hd += 1

        print("\n--- Data Analysis Summary ---")
        print(f"Total Patient Records: {total_records}")
        print(f"Heart Disease Cases: {hd_yes} ({round((hd_yes/total_records)*100, 2)}%)")
        print(f"- Of those with Heart Disease, {bmi_high_hd} have high BMI (>30).")
        print(f"- Of those with Heart Disease, {smoking_hd} are smokers.")
        print("\nAnalysis complete! You can use this CSV file directly with Tableau.")
        
        return {
            'total_records': total_records,
            'hd_cases': hd_yes,
            'high_bmi_hd': bmi_high_hd,
            'smoking_hd': smoking_hd
        }
        
    except FileNotFoundError:
        print(f"Error: {csv_path} not found.")
        return None

if __name__ == '__main__':
    analyze_heart_disease_data('Heart_new2.csv')
