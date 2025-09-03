# Data Dictionary — telehealth_reviews.csv (Synthetic)

| Column           | Type   | Description                                                                 |
|------------------|--------|-----------------------------------------------------------------------------|
| review_id        | str    | Unique synthetic identifier (e.g., R0001).                                  |
| date             | date   | ISO date (YYYY-MM-DD) when the review occurred.                             |
| platform         | str    | Platform label (Zoom, Teams, ClinicPortal, PhoneCall).                      |
| region           | str    | Region label (Rural-BC, Urban-BC, Northern-BC, Coastal-BC).                 |
| age_group        | str    | Age bracket (18-29, 30-44, 45-64, 65+).                                     |
| sentiment_label  | str    | Human-assigned synthetic label (positive, negative, neutral).               |
| comment          | str    | Synthetic patient comment text. No PII, purely generated for this project.  |

**Notes:**  
- This dataset is fully synthetic. It is **not** derived from real patient data.  
- It is intended solely for educational and portfolio purposes.  
