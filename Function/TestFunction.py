def clean_name(name):
    print(name.strip().lower())



clean_name(" Rupam Goswami ")
clean_name(" Ankita Goswami   ") 


employee_list = [
    {'name': 'rupam goswami', 'department': 'operations'},
    {'name': 'rahul kumar', 'department': 'it'},
    {'name': 'amit sharma', 'department': 'finance'},
    {'name': 'priya das', 'department': 'hr'}
]

def clean_employee_names(employee_list):
    for employee in employee_list:
        employee['name'] = employee['name'].strip().title()
    return employee_list




    

