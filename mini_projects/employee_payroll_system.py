print('##########################################################################3')
# JARVIS TECHNOLOGIES
# EMPLOYEE PAYROLL PROCESSING SYSTEM
# VERSION:1.0
# DEVELOPER:JARVIS ENGINEERING LAB
print('##########################################################################3')
"""THIS APPLOCATION CALCULATES EMPLOYEE SALARIES,ALLOWENCES,DEDUCTIONS,AND NET PAYABLE SALARIES"""
COMPANY_NAME="jarvis technologies"
print('##########################################################################3')

def validate_employee(name,employee_id,employee_salary):
    if not name.strip():
        raise ValueError("employee name cannot be empty")
    if not employee_id.strip():
        raise ValueError("employee id cannot be empty")
    if employee_salary<=0:
        raise ValueError("basic salary mut be in positive")
    return True
try:
    result=validate_employee("sameer","23mq1a4248",-5000)
    print("validation_result:",result)
except ValueError as error:
    print("validation failed:",error)
def calculate_salary(employee_salary):
    hra=employee_salary*0.20
    da=employee_salary*0.10
    pf=employee_salary*0.12
    gross_salary=employee_salary+hra+da
    net_salary=gross_salary-pf
    return{"basic_salary":employee_salary,"hra":hra,"da":da,"pf":pf,"gross_salary":gross_salary,"net_salary":net_salary}
result=calculate_salary(50000)
print("basic_salary:",result["basic_salary"])
print("hra:",result["hra"])
print("da:",result["da"])
print("pf:",result["pf"])
print("gross_salary:",result["gross_salary"])
print("net_salary:",result["net_salary"])
def generate_payslip(name,employee_id,salary_details):
    # print("employee payslip")
    print("employee_name:",name)
    print("employee_id:",employee_id)
    print("basic_salary:",salary_details["basic_salary"])
    print("hra:",salary_details["hra"])
    print("da:",salary_details["da"])
    print("pf:",salary_details["pf"])
    print("gross_salary:",salary_details["gross_salary"])
    print("net_salary:",salary_details["net_salary"])
generate_payslip("sameer","23mq1a4248",result)
def main():
    print("EMPLOYEE PAYROLL SYSTEM")
    name=input("enter employee name:",)
    employee_id=input("enter a employee id:",)
    try:
        employee_salary=float(input("enter a basic salary:",))
        validation_result=validate_employee(name,employee_id,employee_salary)
        if validation_result:
            salary_details=calculate_salary(employee_salary)
            generate_payslip(name,employee_id,salary_details)
    except ValueError as error:
        print("error:",error)
if __name__=="__main__":
    main()
print('########################################################################3')
