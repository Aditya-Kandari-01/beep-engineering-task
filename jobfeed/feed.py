"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    # first fix just convert everything to lowercase letters
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""

    # now we need it back to return fresher or internship parameters
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", experience)
    # it should return the intial num not the last num from the list
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    # the problem is of case-sensitivity in the company,title and city thus it is treating it as different fields
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].strip().lower()
             ,j["title"].strip().lower()
             , j["city"].strip().lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search jobs by city, role and fresher eligibility."""

    # first removing duplicate jobs 
    results = dedupe(jobs)
    print(results)

    # keep only jobs eligible for freshers.
    if fresher_only:
        results = [job for job in results if is_fresher(job)]

    # compares normalized city names, so Bangalore and Bengaluru are treated same
    if city:
        target_city = normalize_city(city)
        results = [
            job for job in results
            if normalize_city(job["city"]) == target_city
        ]
    # performs a case-insensitive partial match against the job title
    if role_contains:
        query = role_contains.strip().lower()
        results = [
            job for job in results
            if query in job["title"].lower()
        ]

    # Newest jobs first
    results.sort(key=lambda job: job["posted_on"], reverse=True)

    return results
