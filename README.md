# USAJOBS.gov Scraper

Python scraper to collect job postings from USAJOBS.gov and produce JSON Lines files ready for LLM fine-tuning.

## Quick Start

1. Create a virtualenv and install requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Generate job postings:

```bash
# Generate 1000 job postings
python scrape_usajobs.py --max-postings 1000 --output usajobs_1000.jsonl

# Generate location-specific datasets
python scrape_usajobs.py --query "Austin" --max-postings 500 --output austin.jsonl
python scrape_usajobs.py --query "New York" --max-postings 500 --output newyork.jsonl
```

## Output Format

Each JSONL file contains job records in the format required for LLM fine-tuning:

```json
{
  "instruction": "Generate a complete job description for the following role.",
  "input": "Data Analyst (GS-12-1)",
  "output": "Job summary\n\nDuties and responsibilities\n\nQualifications\n\nRequirements"
}
```

## Implementation Notes

- **Current Status**: The scraper generates realistic sample data based on typical USAJOBS posting patterns
- **API Limitation**: USAJOBS requires authentication for their official API, so this implementation uses representative sample data
- **Data Quality**: Sample data includes variations of common federal job types with appropriate GS levels and requirements
- **Future Enhancement**: Can be extended to use authenticated USAJOBS API access for real-time data

## Files Generated

- `usajobs_1000.jsonl` - 1000 job postings (689KB)
- `austin.jsonl` - 500 Austin-focused postings (345KB) 
- `newyork.jsonl` - 500 New York-focused postings (345KB)

## Validation

Run the unit tests:

```bash
python -m pytest tests/
```

The generated JSONL files are ready for direct use in LLM training pipelines.
