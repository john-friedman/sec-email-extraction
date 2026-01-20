from datamule import Portfolio
import csv
from collections import defaultdict

# Load data from csv and group by file_type
accessions_by_type = defaultdict(set)

with open('sec_email_findings.csv', 'r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    
    for row in reader:
        filename = row['filename']
        accession = row['accession']
        file_type = row['file_type']
        
        # Check if filename ends with .htm or .html
        if filename.endswith('.htm') or filename.endswith('.html'):
            # Add accession to the appropriate file_type group
            accessions_by_type[file_type].add(accession)

# Separate into main categories and "other"
main_categories = {}
other_accessions = set()

for file_type, accessions_set in accessions_by_type.items():
    if len(accessions_set) >= 10:
        main_categories[file_type] = accessions_set
    else:
        other_accessions.update(accessions_set)

# Print summary
total_main = sum(len(accs) for accs in main_categories.values())
print(f"Found {total_main + len(other_accessions)} unique accessions")
print(f"  Main categories (>=10 filings): {len(main_categories)} types, {total_main} accessions")
print(f"  Other (<10 filings): {len(other_accessions)} accessions")

for file_type, accs in sorted(main_categories.items(), key=lambda x: len(x[1]), reverse=True):
    print(f"    {file_type}: {len(accs)} accessions")

# Download submissions grouped by document type
for file_type, accessions_set in main_categories.items():
    accessions_list = list(accessions_set)
    safe_dir_name = file_type.replace('/', '')
    print(f"\nDownloading {len(accessions_list)} submissions for document type: {file_type}")
    
    portfolio = Portfolio(f'emails/{safe_dir_name}')
    portfolio.download_submissions(
        accession_numbers=accessions_list,
        document_type=file_type
    )
    
    print(f"Downloaded {len(accessions_list)} submissions to emails/{safe_dir_name}")

# Download "other" category without document_type filter
if other_accessions:
    accessions_list = list(other_accessions)
    print(f"\nDownloading {len(accessions_list)} submissions for 'other' category")
    
    portfolio = Portfolio('emails/other')
    try:
        portfolio.download_submissions(
            accession_numbers=accessions_list
        )
    except:
        pass
    
    print(f"Downloaded {len(accessions_list)} submissions to emails/other")

print(f"\nAll submissions downloaded to emails/* portfolios")