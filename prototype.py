import warnings
warnings.filterwarnings("ignore")

import sys
import subprocess
import pkg_resources

# List of required packages
required_packages = [
    "pyfiglet", "numpy", "pandas", "matplotlib", 
    "scikit-learn", "reportlab", "openpyxl"
]

# Function to install a package
def install_package(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Check for missing packages and install them
missing_packages = []
for package in required_packages:
    try:
        __import__(package)
    except ImportError:
        missing_packages.append(package)

if missing_packages:
       for package in missing_packages:
        install_package(package)

import pyfiglet
import time
import webbrowser
from datetime import datetime
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import cross_val_score
from pyfiglet import Figlet
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

warnings.filterwarnings("ignore")

# Function to typewrite text
def typewriter(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.001)

# Function to create a PDF health report
def create_pdf(user_name, age, gender, bmi, prediction_result):
    # Define the file name
    date_str = datetime.now().strftime("%d-%m-%Y")
    file_name = f"{user_name}_{date_str}_Health_Report.pdf"
    file_path = os.path.join('Reports', file_name)

    # Create a canvas object
    c = canvas.Canvas(file_path, pagesize=letter)
    width, height = letter

    # Add title
    c.setFont("Helvetica-Bold", 20)
    c.drawString(100, height - 100, "CardioFlow Health Report")

    # Add user details
    c.setFont("Helvetica", 12)
    c.drawString(100, height - 150, f"Health Report for: {user_name}")
    c.drawString(100, height - 170, f"Age: {age}")
    c.drawString(100, height - 190, f"Gender: {gender}")
    c.drawString(100, height - 210, f"BMI: {bmi}")
    c.drawString(100, height - 230, f"Date: {date_str}")

    # Add prediction result and suggestions
    c.drawString(100, height - 280, f"Prediction Result: {prediction_result * 100:.2f}% chance of heart disease.")
    c.drawString(100, height - 300, "Suggestions:")
    if prediction_result > 0.5:
        c.drawString(100, height - 320, "- Please consult with a cardiologist as soon as possible.")
        c.drawString(100, height - 340, "- Adopt a healthier lifestyle with a balanced diet and regular exercise.")
        c.drawString(100, height - 360, "- Avoid smoking and alcohol consumption.")
    else:
        c.drawString(100, height - 320, "- Maintain a healthy lifestyle with a balanced diet and regular exercise.")
        c.drawString(100, height - 340, "- Regular check-ups with your doctor are recommended.")
        c.drawString(100, height - 360, "- Avoid smoking and excessive alcohol consumption.")

    # Save the PDF
    c.save()

    typewriter(f"\nHealth Report saved successfully: {file_path}")
    return file_path

# Main function for CardioFlow
def main():   
    # Logo
    f = Figlet(font='slant')
    print(f.renderText('      CardioFlow'))

    # Project Header
    header = '\t\t\tWelcome to Cardio flow\n\t\tThe AI powered Cardiovascular forecast\n'
    typewriter(header)

    # Typewrite description
    description = "\nCardioFlow is an AI predicting software to forecast the chances of cardiovascular diseases.\n"
    typewriter(description)

    # Ask for user's name
    user_name = input("Please enter your name: ")
    typewriter(f"Hello {user_name}, nice to meet you!")

    # Function to handle CardioFlow
    def cardiopredict():
        # Data
        excel_file_path = os.path.join('Datasets', 'cfdt.xlsx')
        df = pd.read_excel(excel_file_path)

        x1_values = df['BMI'].tolist()
        x2_values = df['SMK'].tolist()
        x3_values = df['ALC'].tolist()
        x4_values = df['STR'].tolist()
        x5_values = df['SEX'].tolist()
        x6_values = df['AGE'].tolist()
        x7_values = df['DIA'].tolist()
        x8_values = df['PA'].tolist()
        x9_values = df['NHS'].tolist()
        x10_values = df['AST'].tolist()
        x11_values = df['KD'].tolist()
        x12_values = df['PH'].tolist()
        x13_values = df['MH'].tolist()
        x14_values = df['DIW'].tolist()
        x15_values = df['GH'].tolist()
        x16_values = df['SC'].tolist()
        x17_values = df['RC'].tolist()
        y_values = df['OC'].tolist()

        # Create a DataFrame
        data = pd.DataFrame({
            'BMI': x1_values,
            'SMK': x2_values,
            'ALC': x3_values,
            'STR': x4_values,
            'SEX': x5_values,
            'AGE': x6_values,
            'DIA': x7_values,
            'PA': x8_values,
            'NHS': x9_values,
            'AST': x10_values,
            'KD': x11_values,
            'PH': x12_values,
            'MH': x13_values,
            'DIW': x14_values,
            'GH': x15_values,
            'SC': x16_values,
            'RC': x17_values,
            'OC': y_values
        })

        # Split data into features and target
        X = data[['BMI','SMK','ALC','STR','SEX','AGE','DIA','PA','NHS','AST','KD','PH','MH','DIW','GH','SC','RC']]
        y = data['OC']

        # Split data into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

        # Create and fit the linear regression model
        model = LinearRegression()
        model.fit(X_train, y_train)

        typewriter("\nPlease wait while Loading...")
        time.sleep(3)
        typewriter("\nLoading Complete\n")

        while True:
            choice = input("\n\nMenu:\n1. Run the Prediction\n2. Code Particulars\n3. Exit Program\nEnter your choice (1-3): ")

            if choice == '2':
                # Train-Test Split Evaluation
                num_train = len(X_train)
                num_test = len(X_test)
                typewriter(f"Train-Test Split Evaluation\nNumber of Training Data Points: {num_train}\nNumber of Testing Data Points: {num_test}")

                y_pred = model.predict(X_test)

                # Plotting Train-Test Split Evaluation
                plt.bar(['Training', 'Testing'], [num_train, num_test], color=['blue', 'green'])
                plt.xlabel('Data Split')
                plt.ylabel('Number of Data Points')
                plt.title('Train-Test Split Evaluation')
                time.sleep(5)
                plt.show()

                # Cross Validation
                cross_val_scores = cross_val_score(model, X, y, cv=5, scoring='neg_mean_squared_error')
                avg_mse = -np.mean(cross_val_scores)
                typewriter(f"\nCross-Validation\nMean Squared Error (MSE): {avg_mse}")

                # Plotting Cross Validation
                plt.bar(range(1, 6), -cross_val_scores, color='purple')
                plt.xlabel('Cross Validation Fold')
                plt.ylabel('Negative Mean Squared Error')
                plt.title('Cross Validation')
                time.sleep(5)
                plt.show()

                # Root Mean Squared Error (RMSE)
                rmse = (avg_mse)**0.5
                time.sleep(2)
                typewriter(f"\nRoot Mean Squared Error: {rmse}")

            elif choice == '1':
                # Train the Model
                # Take Input
                bmi_input = float(input('\nEnter your BMI: '))
                smk_qstn = str(input('\nDo you smoke ?(y/n): '))
                alc_qstn = str(input('\nDo you consume alcohol ?(y/n): '))
                str_qstn = str(input('\nDid you ever suffer a Heart stroke ?(y/n): '))
                sex_qstn = str(input('\nEnter your sex (m/f) NO OTHERS ALLOWED : '))
                age_input = float(input('\nEnter your age (years only): '))
                dia_qstn = str(input('\nAre you suffering from Diabetes ?(y/n): '))
                pa_qstn = str(input('\nDo you perform any Physical activity everyday ?(y/n): '))
                nhs_input = float(input('\nEnter your average hours of sleep: '))
                ast_qstn = str(input('\nAre you suffering or have suffered from asthama?(y/n): '))
                kd_qstn = str(input('\nAre you suffering from any Kidney diseases ?(y/n): '))
                ph_input = float(input('\nEnter from how many days you are having Physical health problems(0 to 30): '))
                mh_input = float(input('\nEnter from how many days you are having Mental health problems(0 to 30): '))
                diw_qstn = str(input('\nDo you have any difficulty in walking ?(y/n): '))
                gh_qstn = str(input('\nHow do you rank your General Health ?  Poor(p)  Fair(f)  Good(g)  Very Good(v)  Excellent(e): '))
                sc_qstn = str(input('\nAre you suffering from Skin Cancer ?(y/n): '))
                rc_qstn = str(input('\nEnter your Ethinicity  Asian(a)  White(w)  Black(b)  Spanish(s)  Alaskan(al)  Other(o): '))

                smk_input = 1 if smk_qstn == 'y' else 0
                alc_input = 1 if alc_qstn == 'y' else 0
                str_input = 1 if str_qstn == 'y' else 0
                dia_input = 1 if dia_qstn == 'y' else 0
                pa_input = 1 if pa_qstn == 'y' else 0
                ast_input = 1 if ast_qstn == 'y' else 0
                kd_input = 1 if kd_qstn == 'y' else 0
                diw_input = 1 if diw_qstn == 'y' else 0
                sc_input = 1 if sc_qstn == 'y' else 0

                # Map for gh_qstn values
                gh_map = {'p': 0, 'f': 1, 'g': 2, 'v': 3, 'e': 4}
                gh_input = gh_map.get(gh_qstn, None)  # Default to None if invalid input

                # Map for rc_qstn values
                rc_map = {'b': 0, 'o': 1, 's': 2, 'al': 3, 'w': 4, 'a': 5}
                rc_input = rc_map.get(rc_qstn, None)  # Default to None if invalid input

                # Map for sex_qstn values
                sex_input = 1 if sex_qstn == 'm' else 0 if sex_qstn == 'f' else None


                # Make Prediction
                user_data = np.array([[bmi_input, smk_input, alc_input, str_input, sex_input, age_input, dia_input, pa_input, nhs_input, ast_input, kd_input, ph_input, mh_input, diw_input, gh_input, sc_input, rc_input]])
                prediction = model.predict(user_data)[0]
                typewriter(f"Your Cardiovascular disease prediction probability is: {prediction * 100:.2f}%")

                # Create PDF report
                report_path = create_pdf(user_name, age_input, sex_qstn, bmi_input, prediction)
                time.sleep(5)
                webbrowser.open(report_path)

            elif choice == '3':
                typewriter("\nThank you for using CardioFlow. Goodbye!")
                break

            else:
                typewriter("Invalid choice. Please select a valid option.")

    cardiopredict()

# Run the main function
if __name__ == "__main__":
    main()

