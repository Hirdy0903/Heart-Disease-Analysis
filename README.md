# Heart Disease Data Analysis and Visualization

## Project Overview
Heart disease remains one of the leading causes of mortality worldwide. Its impact continues to grow due to lifestyle changes, poor dietary habits, and a lack of physical activity. Despite advances in medicine, prevention and early detection remain critical in reducing the risk of severe outcomes.

This project utilizes advanced data visualization (Tableau) and web integration (Flask) to analyze large-scale health data related to heart disease. The objective is to transform raw data into meaningful dashboards, highlight key risk factors, and identify correlations that support better decision-making for healthcare providers, policymakers, and individuals.

### Key Scenarios Addressed
1. **Clinical Analysis**: Assisting cardiologists in understanding which lifestyle factors contribute most to the increase in heart disease cases among middle-aged patients (segmenting by age, BMI, smoking, etc.).
2. **Policy Making**: Enabling public health officials to study trends across demographics and recommend policies (fitness programs, tobacco regulations, healthier food options).
3. **Personal Health Monitoring**: Providing individuals with simplified dashboards to proactively visualize health risks compared to healthy benchmarks, encouraging proactive lifestyle changes.

## Business Problem & Requirements
**Problem Statement**: Analyzing large datasets regarding patient demographics, genetics, lifestyle choices, and clinical indicators requires advanced tools to extract actionable insights for diverse stakeholders.

**Business Requirements**:
- An interactive dashboard comparing heart disease outcomes based on factors like BMI, Smoking, Alcohol intake, and Physical Activity.
- Trend analyses segmented by Age Category and Race.
- Accessible, responsive web integration to present Tableau dashboards to the public and decision-makers without requiring native Tableau software.

## Social and Business Impact
By democratizing access to this data:
- **Hospitals/Clinics** can optimize targeted awareness campaigns.
- **Governments** can allocate funds more efficiently for public health policies.
- **Individuals** gain an interactive educational tool to manage health risks.

## Repository Contents
- `Heart_new2.csv`: Raw dataset containing 300k+ anonymized patient records.
- `data_analysis.py`: Pure Python script to parse the CSV dataset, calculate statistics, and print actionable insights prior to visualization.
- `app.py`: Simple Flask web application acting as a host for embedding the final Tableau dashboards.
- `templates/index.html`: Responsive HTML interface stylized for the project.
- `Documentation.md`: Step-by-step project development procedure detailing Tableau integration, design specifications, and calculation fields.
- `Video_Script.md`: Structured outline for recording the end-to-end presentation.

## Setup Instructions

### 1. Data Analysis Execution
Ensure you have Python installed. The analysis script uses Python's built-in libraries, so no complex installations are required!
Run the setup script to generate data insights:
```bash
py data_analysis.py
```
This script will parse `Heart_new2.csv` and output critical statistics describing heart disease prevalence, high BMI correlations, and smoking effects.

### 2. Tableau Visualization
1. Open Tableau (Public or Desktop).
2. Connect directly to the Text File `Heart_new2.csv` downloaded in your repository.
3. Follow the steps in `Documentation.md` to build out the required visualizations, dashboards, and stories.
4. Publish your dashboard to Tableau Public and copy the resulting HTML Embed string.

### 3. Web UI Integration
1. Open `templates/index.html`.
2. Locate the comment `<!-- Paste Tableau Embed Code Below -->`.
3. Replace the placeholder text with your Tableau Embed Code.
4. Install Flask if necessary (`py -m pip install flask`).
5. Run the web server:
```bash
py app.py
```
6. Navigate to `http://localhost:5000` to view your fully integrated Data Intelligence application.
