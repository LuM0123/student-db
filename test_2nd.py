from mysqlhelper import MySqlHelper

studenthelper = MySqlHelper(host='127.0.0.1', user='root', password='ConnieMin2000123!', database='stu_db')

expected_result = [(1, 'Mary', 'Zhang', '170cm'), (4, 'Katy', 'Xu', '158cm'), (5, 'Olivia', 'Cheng', '165cm')]

real_result = studenthelper.SELECT("SELECT * FROM Students")

assert real_result == expected_result

expected_result_2nd = [(1, 'Mary', 'Zhang', '170cm'), (4, 'Katy', 'Xu', '158cm'), (5, 'Olivia', 'Cheng', '165cm'), (6, 'Valerie', 'Elizabeth', '156cm')]

real_result_2nd = studenthelper.INSERT("INSERT INTO Students (StuID, FirstName, LastName, Height) VALUES (6, 'Valerie', 'Elizabeth', '156cm')")

student = studenthelper.SELECT("SELECT * FROM Students")

assert student == expected_result_2nd


