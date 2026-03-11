# Heart Disease Data Analytics: Step-by-Step Procedure

## Phase 1: Problem Understanding & Data Extraction
**Goal:** Address the leading cause of mortality using data insights for three targeted scenarios (Cardiologists, Government Health Departments, and Individuals). 
- Business impact focuses on preventive care and tailored awareness.
- Utilize the raw anonymized clinical indicators, lifestyle choices, and demographics from `Heart_new2.csv`.
- Run Python analysis script `data_analysis.py` to extract core statistics and insights to serve to the web application.

## Phase 2: Data Connectivity
**Goal:** Connect the data to Tableau.
1. Script execution (`data_analysis.py`) successfully calculates overarching statistics.
2. **Tableau Integration**: 
   - Open Tableau.
   - Choose *Connect -> To a File -> Text file*.
   - Select `Heart_new2.csv` directly from your repository to begin visualizations.

## Phase 3: Data Preparation in Tableau
**Goal:** Cleanse and format fields for visualization.
1. Navigate to the Data Source tab.
2. Group Ages: E.g., combine `80 or older` logically or filter them.
3. Replace aliases: e.g., for `Diabetic` - merge `No, borderline diabetes` appropriately if required.
4. Convert `BMI`, `MentalHealth`, `PhysicalHealth`, and `SleepTime` measures from string/discrete (if misclassified) to Continuous Measures.

## Phase 4: Data Visualizations Design
**Goal:** Provide specific visual answers to the scenarios.

### Unique Visualizations (Minimum 5 required):
1. **BMI vs. Age Group Scatter/Bubble Chart**: 
   - Size by count of `HeartDisease = Yes`.
   - **Scenario 1 Focus (Dr. Sharma)**: Identifies if higher BMI in middle-age strongly correlates with disease.
2. **Dual-Axis Bar and Line graph (Race vs. Disease Prevalence)**:
   - Bar = Total Population, Line = Heart Disease % Rate.
   - **Scenario 2 Focus (Ramesh)**: Assists in policy-making across varying demographics.
3. **Stacked Bar Chart (Lifestyle Breakdown)**:
   - Smoking & Alcohol intake separated by `Sex`. Show composition of healthy vs. diseased.
4. **Heatmap (General Health vs. Sleep Time)**:
   - Intensity marked by the ratio of heart stroke occurrences.
   - **Scenario 3 Focus (Anita)**: Helps benchmark daily habits against historical outcomes.
5. **Geographic Map (If State data added) / Alternatively: Tree Map of Comorbidities**:
   - E.g., Asthma, Skin Cancer, Diabetic, Kidney Disease frequency in heart patients.

## Phase 5: Dashboard Configuration
**Goal:** Responsive UI, filter utilization, and calculation fields.

### Layout & Design
1. **Resolution**: Set size to *Automatic* or *Fixed Web Page* (e.g., 1366x768) to ensure smooth embedding.
2. **Calculation Fields**:
   - *Risk Score*: `IF [BMI] > 30 OR [Smoking] = 'Yes' THEN 'High Risk' ELSE 'Low Risk' END`
   - *Comorbidity Count*: `INT([Diabetic]=='Yes') + INT([Asthma]=='Yes') + INT([KidneyDisease]=='Yes')`
3. **Data Filters**: 
   - Add global interactive filters for **AgeCategory** and **Sex** at the top.
   - Apply them to *All Using This Data Source*.

## Phase 6: Story Creation
**Goal:** Present a narrative spanning 4 Scenes.
- **Scene 1 (The Scale of the Problem):** Headline stats showing the proportion of disease vs. non-disease in the dataset.
- **Scene 2 (The Inherent Risks):** Age, Sex, and Race correlations.
- **Scene 3 (Lifestyle Factors - The Controllables):** Deep dive into BMI, Smoking, Alcohol, and Physical Activity.
- **Scene 4 (Conclusion & Personal Benchmarks):** Interactive section where users can dial in their stats to see where they fall on the Comorbidity Tree Map.

## Phase 7: Web Integration
**Goal:** Embed the story in an external Flask app.
1. Once your Tableau Story is finalized, select **Server > Tableau Public > Save to Tableau Public**.
2. Visit your profile on the web, click the "Share" icon on the viz, and secure the **Embed Code**.
3. Paste the code into `d:/HeartDisease/templates/index.html` where instructed.
4. Run `app.py` and interact with the finalized application at port 5000.  

## Phase 8: Performance Testing
**Goal:** Ensure fast rendering times.
- **Amount of Data Rendered**: Optimize by using an Extract rather than a Live connection. The extraction compresses the 300k+ rows efficiently.
- **Filter performance**: Filter execution time should be <1 second due to the local extract in Tableau.
