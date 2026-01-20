from datamule import Portfolio
import csv
import os
import re

# Regex pattern to extract email addresses
email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'

# Open CSV file for writing
with open('sec_emails.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['accession', 'filename', 'email_address', 'file_type']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    
    # List all directories in emails
    emails_base = 'emails'
    for file_type in os.listdir(emails_base):
        dir_path = os.path.join(emails_base, file_type)
        
        # Skip if not a directory
        if not os.path.isdir(dir_path):
            continue
            
        print(f"\nProcessing portfolio: emails/{file_type}")
        
        portfolio = Portfolio(f'emails/{file_type}')
        count = 0
        
        for sub in portfolio:
            count += 1
            
            if count % 50 == 0:
                print(f"  Processed {count} submissions in {file_type}")
            
            for doc in sub:
                # Get filename from document path
                filename = os.path.basename(doc.path)
                
                # Only process .htm and .html files
                if filename.endswith('.htm') or filename.endswith('.html'):
                    try:
                        text = doc.text
                        
                        # Extract all email addresses from the text
                        emails_found = re.findall(email_pattern, text)
                        
                        # Remove duplicates while preserving order
                        emails_found = list(dict.fromkeys(emails_found))
                        
                        # Write each email address as a separate row
                        for email_address in emails_found:
                            writer.writerow({
                                'accession': sub.accession,
                                'filename': filename,
                                'email_address': email_address,
                                'file_type': file_type
                            })
                    
                    except Exception as e:
                        print(f"    Error processing {sub.accession}/{filename}: {e}")
        
        print(f"  Completed {file_type}: {count} submissions processed")

print("\nEmail extraction complete! Results saved to sec_emails.csv")