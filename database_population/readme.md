# Database Population  

This folder contains the work from **Day 4** of the project.  

---

## 📂 Contents  
- `cleaned_sat_results.csv` → Cleaned SAT results dataset.  
- `upload_script.py` → Python script to upload data into PostgreSQL.  
- `find_bad_dbn.py`, `force_upload.py`, `check_data.py` → Utility scripts for data validation.  
- `sat_modeling.ipynb` → Notebook for data cleaning and transformation.  

---

## 🧾 NYC SAT Results – Dataset Structure  

Below is a description of the key columns in the NYC SAT results dataset.  
This reference helps understand what each field represents during cleaning and ingestion.  

| Column Name                       | Description                                                                 |
|----------------------------------|-----------------------------------------------------------------------------|
| DBN                              | District Borough Number, a unique code identifying each school (e.g., 01M292) |
| School Name                      | The full official name of the high school                                  |
| Num of SAT Test Takers           | Number of students from the school who took the SAT exam                   |
| SAT Critical Reading Avg. Score  | Average score achieved in the Critical Reading section (valid: 200–800)    |
| SAT Math Avg. Score              | Average score achieved in the Math section (valid: 200–800)                |
| SAT Writing Avg. Score           | Average score achieved in the Writing section (valid: 200–800)             |
| SAT Critical Readng Avg. Score   | Duplicate of Critical Reading score with a typo in the column name         |
| internal_school_id               | Potential system-generated school ID                                       |
| contact_extension                | Phone extension (e.g., "x234") — often null or inconsistent                |
| pct_students_tested              | Percentage of students tested (as string, e.g., "85%", "N/A")              |
| academic_tier_rating             | Performance tier (scale 1–4), may contain nulls                            |

---

## 📈 Key Results  
- Cleaned SAT dataset and ensured unique DBN keys.  
- Removed duplicate/erroneous columns (e.g., `SAT Critical Readng Avg. Score`, `internal_school_id`, `contact_extension`).  
- Converted `pct_students_tested` into numeric format.  
- Successfully uploaded cleaned data into PostgreSQL.  
- Implemented validation scripts to check database population.  

---

📂 **Source**: [Kaggle – NYC SAT Results Dataset](https://www.kaggle.com/datasets/new-york-city/new-york-city-sat-results)  
