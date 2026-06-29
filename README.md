# Candidate Profile Transformer

## Overview

Candidate Profile Transformer is a Python-based application that consolidates candidate information from multiple data sources into a single canonical profile.

The project demonstrates data integration, normalization, conflict resolution, provenance tracking, confidence scoring, and configurable output projection.

This project was developed as part of the Eightfold AI Software Engineering assignment.

---

## Features

* Read candidate information from a structured Recruiter CSV.
* Read candidate information from an unstructured Resume PDF.
* Merge multiple sources into a canonical candidate profile.
* Normalize phone numbers using E.164 format.
* Preserve provenance (source tracking).
* Assign confidence scores.
* Generate configurable output using JSON configuration files.
* Export the final canonical profile as JSON.

---

## Project Structure

```
eightfold-candidate-transformer/

│
├── config/
│   ├── default.json
│   └── custom.json
│
├── input/
│   ├── recruiter.csv
│   └── M CHANNAVEERESHA.pdf
│
├── output/
│   └── profile.json
│
├── src/
│   ├── main.py
│   ├── merger.py
│   ├── projection.py
│   │
│   ├── parser/
│   │      ├── csv_parser.py
│   │      └── resume_parser.py
│   │
│   └── normalizer/
│          └── phone.py
│
├── README.md
└── requirements.txt
```

---

## Technologies

* Python 3.11
* Pandas
* PDFPlumber
* Phonenumbers

---

## Workflow

```
Recruiter CSV
        │
        ▼
CSV Parser

Resume PDF
        │
        ▼
Resume Parser

        ▼
Normalization

        ▼
Merge Engine

        ▼
Confidence Assignment

        ▼
Projection Layer

        ▼
Canonical Profile JSON
```

---

## Running the Project

Install dependencies

```
pip install -r requirements.txt
```

Run

```
python src/main.py
```

Generated Output

```
output/profile.json
```

---

## Assumptions

* Each CSV row represents one candidate.
* Resume PDF contains readable text.
* Recruiter CSV is treated as a trusted structured source.
* Resume provides additional candidate information.

---

## Future Improvements

* NLP-based resume parsing
* Better skill extraction
* Fuzzy matching for names
* AI-assisted confidence scoring
* Support for additional data sources (LinkedIn, GitHub API)

---

## Author

Channaveeresha Meti
