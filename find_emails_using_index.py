import csv
from datamule import Index

index = Index()

common_email_domains = [
    "gmail.com",
    "yahoo.com",
    "outlook.com",
    "hotmail.com",
    "icloud.com",
    "aol.com",
    "protonmail.com",
    "mail.com",
    "zoho.com",
    "yandex.com",
    "gmx.com",
    "inbox.com",
    "live.com",
    "msn.com",
    "me.com",
    "mac.com",
    "yahoo.co.uk",
    "yahoo.co.in",
    "fastmail.com",
    "tutanota.com"
]

# Open CSV file for writing
with open('sec_email_findings.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['accession', 'filing_date', 'filename', 'file_type', 'domain']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    
    # Write header
    writer.writeheader()
    
    # Search for each domain
    for domain in common_email_domains:
        print(f"\nSearching for @{domain}...")
        
        results = index.search_submissions(
            text_query=f'"@{domain}"',
            requests_per_second=5.0,
            quiet=False,
        )
        
        # Write each result to CSV
        for result in results:
            # Extract the _id and split at colon
            doc_id = result['_id']
            accession, filename = doc_id.split(':', 1)
            
            # Extract filing date and file type from _source
            filing_date = result['_source'].get('file_date', '')
            file_type = result['_source'].get('file_type', '')
            
            # Write row to CSV
            writer.writerow({
                'accession': accession,
                'filing_date': filing_date,
                'filename': filename,
                'file_type': file_type,
                'domain': domain
            })
        
        print(f"Found {len(results)} results for @{domain}")

print("\nCSV file created successfully!")