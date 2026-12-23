# MEDSAFE AI

### AI-Based Medical Equipment Failure Prediction and Intelligent Maintenance System



## Project Overview

MEDSAFE AI is an AI-powered medical equipment analytics and maintenance system. It uses Machine Learning, Data Analytics and Explainable AI to analyse historical medical device records and support maintenance planning.



## Project Objectives

\- Analyse historical medical equipment data.

\- Classify equipment maintenance requirements.

\- Identify equipment-related risk factors.

\- Analyse failure events, downtime and maintenance costs.

\- Explain model predictions using SHAP.

\- Generate maintenance priorities, recommendations and reports.



## Project Modules



### Module 1 â€“ Failure Prediction

\- Data preprocessing

\- Random Forest classification

\- Maintenance class prediction

\- Model evaluation

\- Feature importance analysis

\- Flask dashboard



### Module 2 â€“ Intelligent Risk Analysis

\- Failure history analysis

\- Risk factor analysis

\- Failure event analysis

\- Downtime analysis

\- Maintenance cost analysis

\- Explainable AI using SHAP

\- Maintenance review alerts



### Module 3 â€“ Smart Maintenance

\- Device Health Indicator

\- Maintenance Priority Classification

\- Smart Maintenance Recommendations

\- Maintenance Scheduling

\- Maintenance History

\- Maintenance Reports

\- Maintenance Notifications and Reminders



## Technologies Used



| Category | Technology |

|---|---|

| Programming | Python |

| Data Analysis | Pandas, NumPy |

| Machine Learning | Scikit-learn |

| Algorithm | Random Forest |

| Explainable AI | SHAP |

| Visualization | Matplotlib |

| Web Framework | Flask |

| Frontend | HTML, CSS, JavaScript |

| Version Control | Git, GitHub |



## Dataset



Dataset files:

\- Medical\_Device\_Failure\_dataset.csv

\- cleaned\_medical\_device.csv



The cleaned dataset contains 4,149 records.



Important features include device ID, device type, manufacturer, age, failure-event count, downtime, maintenance cost, maintenance frequency and maintenance class.



## Project Structure



```text

MEDSAFE-AI/

â”œâ”€â”€ app.py

â”œâ”€â”€ data/

â”œâ”€â”€ models/

â”œâ”€â”€ modules/

â”‚   â”œâ”€â”€ failure\_prediction/

â”‚   â”œâ”€â”€ risk\_analysis/

â”‚   â””â”€â”€ smart\_maintenance/

â”œâ”€â”€ reports/

â”œâ”€â”€ templates/

â”œâ”€â”€ requirements.txt

â””â”€â”€ README.md

```



## Installation



Clone the repository:



```bash

git clone https://github.com/jeeveshwary999/MEDSAFE-AI.git

```



Install dependencies:



```bash

pip install -r requirements.txt

```



## Execution



Run the web application:



```bash

python app.py

```



Run Module 2:



```bash

python modules/risk\_analysis/risk\_analysis.py

python modules/risk\_analysis/risk\_factors.py

python modules/risk\_analysis/failure\_events.py

python modules/risk\_analysis/downtime\_analysis.py

python modules/risk\_analysis/cost\_analysis.py

python modules/risk\_analysis/explainable\_ai.py

python modules/risk\_analysis/safety\_alerts.py

```



Run Module 3 in this order:



```bash

python modules/smart\_maintenance/device\_health.py

python modules/smart\_maintenance/maintenance\_priority.py

python modules/smart\_maintenance/maintenance\_recommendations.py

python modules/smart\_maintenance/maintenance\_scheduler.py

python modules/smart\_maintenance/maintenance\_history.py

python modules/smart\_maintenance/maintenance\_report.py

python modules/smart\_maintenance/maintenance\_notifications.py

```



## Generated Reports



Reports are stored in the `reports/` directory.



They include:

\- SHAP feature importance graph

\- Maintenance review alerts

\- Device health scores

\- Maintenance priorities

\- Maintenance recommendations

\- Maintenance schedules

\- Maintenance history

\- Maintenance reminders



## GitHub Repository



https://github.com/jeeveshwary999/MEDSAFE-AI



Branches:

\- `main` â€“ Integrated project

\- `development` â€“ Development and integration work



## Limitations



\- The current model performs maintenance-class classification; future device-failure prediction is not independently validated.

\- Device health scores are prototype indicators based on historical data.

\- Maintenance priority thresholds and scheduling intervals are illustrative.

\- Maintenance recommendations do not replace qualified biomedical engineering decisions.

\- Notifications currently generate reports rather than sending actual emails or SMS.

\- Negative maintenance-cost records require further investigation.



## Conclusion



MEDSAFE AI combines Machine Learning, Data Analytics, Explainable AI and Smart Maintenance into a modular medical equipment maintenance system.



\*\*MEDSAFE AI â€“ Smarter Analysis for Better Medical Equipment Maintenance.\*\*


