import csv

def read_csv(file_path):
    data=[]
    with open(file_path,mode='r',newline='',encoding='utf-8') as csvfile:
        reader=csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    return data

read_csv('Dane osobowe/dane.csv')