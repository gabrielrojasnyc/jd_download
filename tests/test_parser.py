from importlib import import_module


parser = import_module("parser")


def test_parse_job_page_sample():
    html = open("tests/fixtures/sample_job.html", encoding="utf-8").read()
    job = parser.parse_job_page(html, url="https://www.usajobs.gov/job/123")
    assert job is not None
    assert "Analyst" in job.title
    assert job.summary
    assert job.duties
    assert job.qualifications
    assert job.requirements
