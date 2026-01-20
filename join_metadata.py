from datamule import Book
import pandas as pd

# download data
# book = Book()
# book.download_dataset('sec_accession_cik_table','sec_accession_cik_table.parquet')
# book.download_dataset('sec_submission_details_table','sec_submission_details_table.parquet')

# merge
emails = pd.read_csv('sec_emails.csv')
accession_cik = pd.read_parquet('sec_accession_cik_table.parquet')
submission = pd.read_parquet('sec_submission_details_table.parquet')

emails = emails.rename(columns={'file_type': 'documentType'})

result = emails.merge(accession_cik, left_on='accession', right_on='accessionNumber', how='left').drop(columns='accessionNumber')
result = result.merge(submission[['accessionNumber', 'filingDate', 'reportDate', 'submissionType']], left_on='accession', right_on='accessionNumber', how='left').drop(columns='accessionNumber')

result.to_csv('sec_emails_w_metadata.csv', index=False, encoding='utf-8')
