from jobfeed.feed import search


def make_job(id, title, city, experience, posted_on):
    return {
        "id": id,
        "title": title,
        "company": "Test Company",
        "city": city,
        "experience": experience,
        "posted_on": posted_on,
        "url": f"https://example.com/{id}"
    }


jobs = [
    make_job("J1", "Backend Engineer", "Pune", "Fresher", "2026-11-20"),
    make_job("J2", "Data Analyst", "Pune", "0-2 yrs", "2026-11-25"),
    make_job("J3", "Frontend Developer", "Mumbai", "3-5 years", "2026-11-28"),
    make_job("J4", "Data Analyst", "Bangalore", "1-3 years", "2026-11-15"),
]


def test_search_by_city():
    results = search(jobs, city="Pune")
    assert len(results) == 2
    assert all(job["city"].lower() == "pune" for job in results)


def test_search_by_role():
    results = search(jobs, role_contains="analyst")
    assert len(results) == 2
    assert all("analyst" in job["title"].lower() for job in results)


def test_search_fresher_only():
    results = search(jobs, fresher_only=True)
    assert len(results) == 3
    assert "J3" not in [job["id"] for job in results]


def test_search_combined_filters():
    results = search(jobs, city="Pune", role_contains="analyst")
    assert len(results) == 1
    assert results[0]["id"] == "J2"


def test_search_includes_experienced_jobs_when_requested():
    results = search(jobs, fresher_only=False)
    assert len(results) == 4


def test_search_sorts_newest_first():
    results = search(jobs, fresher_only=False)
    dates = [job["posted_on"] for job in results]
    assert dates == sorted(dates, reverse=True)
