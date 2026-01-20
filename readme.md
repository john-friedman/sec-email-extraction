# SEC Emails

120k email observations extracted from SEC filings, using [datamule](https://github.com/john-friedman/datamule-python).

## How it works
1. `find_emails_using_index.py` - uses [Index()](https://john-friedman.github.io/datamule-python/datamule-python/index/) from [datamule](https://github.com/john-friedman/datamule-python) to search the SEC's full text search endpoint and find common email domain names. Writes to `sec_email_findings.csv`
2. `download_documents_with_email.py` - uses [Portfolio](https://john-friedman.github.io/datamule-python/datamule-python/portfolio/portfolio/#download_submissions). SEC rate limit is 5/s, so highly recommended to use [datamule's sec archive](https://datamule.xyz/) instead. Turns days into ~20 minutes, but costs $0.30 ($1/100k filings).
3. `construct_email_dataset.py` - extracts emails from filings. Writes to `sec_email_findings.csv`.
4. `join_metadata.py` - uses [Book()](https://john-friedman.github.io/datamule-python/datamule-python/book/book/) to add metadata such as cik and filing date. Writes to `sec_emails_w_metadata.csv`

## Plotting

![email](email_domain_race_cumulative.gif)
![email](email_domain_race_lines.gif)

`plot_email_domain_popularity_over_time.py`
`plot_email_domain_popularity_over_time_cumsum.py`