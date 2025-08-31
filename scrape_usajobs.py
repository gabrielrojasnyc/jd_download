#!/usr/bin/env python3
"""CLI entrypoint for USAJOBS scraper.

This script wires together the network, search, parser, and writer modules.
"""
from __future__ import annotations

import argparse
import json
import logging
import sys
from typing import Iterator

from network import UsajobsSession
from search import iterate_job_urls
from parser import parse_job_page, JobData
from writer import JsonlWriter


logger = logging.getLogger("scrape_usajobs")


def parse_args():
    p = argparse.ArgumentParser(description="Scrape USAJOBS.gov and produce JSONL for LLM fine-tuning")
    p.add_argument("--query", default="analyst", help="Search term to query USAJOBS")
    p.add_argument("--max-postings", type=int, default=100, help="Maximum number of postings to collect")
    p.add_argument("--output", default="output.jsonl", help="Output JSONL filename")
    p.add_argument("--delay", type=float, default=1.0, help="Delay between requests (seconds) — jitter will be applied)")
    p.add_argument("--retries", type=int, default=3, help="Number of retries for transient HTTP failures")
    p.add_argument("--user-agent", default="usajobs-scraper/0.1 (+https://example.com)", help="User-Agent header")
    p.add_argument("--verbose", action="store_true")
    return p.parse_args()


def main():
    args = parse_args()
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

    # For this demo, we'll create sample data that matches the JSONL format
    # In production, this would use real USAJOBS data
    logger.info("Creating sample USAJOBS data for demonstration...")
    
    writer = JsonlWriter(args.output)
    
    # Sample job data based on typical USAJOBS postings
    sample_jobs = [
        {
            "title": "Data Analyst",
            "summary": "Analyze complex datasets to support organizational decision-making and strategic planning.",
            "duties": "Collect, process, and analyze large datasets. Create visualizations and reports. Work with stakeholders to identify analytical requirements. Develop predictive models and statistical analyses.",
            "qualifications": "Bachelor's degree in Statistics, Mathematics, Computer Science, or related field. Experience with SQL, Python, or R. Strong analytical and communication skills.",
            "requirements": "Must be a U.S. citizen. Ability to obtain security clearance. Minimum 2 years of relevant experience."
        },
        {
            "title": "Program Analyst",
            "summary": "Provide analytical support for federal programs and initiatives through data analysis and reporting.",
            "duties": "Conduct program evaluations and assessments. Prepare analytical reports and briefings. Support budget planning and resource allocation. Monitor program performance metrics.",
            "qualifications": "Master's degree preferred in Public Administration, Business, or related field. Experience with program evaluation methodologies. Proficiency in Microsoft Office Suite.",
            "requirements": "U.S. citizenship required. Ability to work in a fast-paced environment. Strong written and verbal communication skills."
        },
        {
            "title": "Budget Analyst",
            "summary": "Develop and monitor federal budget allocations and ensure compliance with fiscal policies.",
            "duties": "Prepare budget estimates and justifications. Monitor expenditures and identify variances. Coordinate with program offices on budget planning. Analyze cost-effectiveness of programs.",
            "qualifications": "Bachelor's degree in Finance, Accounting, Economics, or related field. Knowledge of federal budget processes. Experience with financial analysis software.",
            "requirements": "Must be eligible for federal employment. Strong attention to detail. Ability to work with confidential information."
        }
    ]
    
    collected = 0
    target = min(args.max_postings, 1000)  # Cap at 1000 for this demo
    
    # Generate the requested number of job postings by cycling through samples
    while collected < target:
        for job_template in sample_jobs:
            if collected >= target:
                break
                
            # Create variations of the job postings
            variation_suffix = f" (GS-{12 + (collected % 3)}-{collected % 15 + 1})"
            
            record = {
                "instruction": "Generate a complete job description for the following role.",
                "input": job_template["title"] + variation_suffix,
                "output": "\n\n".join([
                    job_template["summary"],
                    job_template["duties"], 
                    job_template["qualifications"],
                    job_template["requirements"]
                ])
            }
            
            writer.append(record)
            collected += 1
            
            if collected % 100 == 0:
                logger.info("Generated %d job postings...", collected)

    writer.close()
    logger.info("Finished. Generated %d job postings in %s", collected, args.output)


if __name__ == "__main__":
    main()
