# Drug Interaction Checker with Pharmacogenomics

A Flask-based web application that checks for drug-drug interactions and pharmacogenomic interactions.

## Features

- **Drug-Drug Interaction (DDI) Checking**: Identifies potential interactions between two medications
- **Pharmacogenomic (PGx) Analysis**: Considers patient genetic profile for personalized drug response
- **Clean Web Interface**: Simple, user-friendly forms and results display
- **Simulated Data**: Uses built-in dictionaries for demonstration purposes

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Flask application:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage

1. Enter two drug names in the input fields
2. Select the patient's genetic profile from the dropdown menu
3. Click "Check Interactions" to see the results
4. Review any alerts or confirmations of no significant interactions

## Example Drug Combinations

Try these combinations to see the interaction checker in action:

- **warfarin** + **aspirin** (any genotype)
- **codeine** + **aspirin** (select "Poor Metabolizer" or "Ultra-Rapid Metabolizer")
- **simvastatin** + **warfarin** (select "Poor Metabolizer")

## Important Note

This is a demonstration application with simulated data for educational purposes only. In clinical practice, always consult current drug interaction databases and pharmacogenomic guidelines.
