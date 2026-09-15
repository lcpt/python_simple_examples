# -*- coding: utf-8 -*-
''' Write CSV file.'''
import csv

with open('write_csv.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerow(['name', 'age'])
    writer.writerow(['John Doe', 30])
  
