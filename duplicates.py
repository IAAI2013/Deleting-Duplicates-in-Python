student_id = {
    'id1': {'Name': ["Ziva"], 'Year': [9], 'Subject': ["English, Maths, Science"]},
    'id2': {'Name': ["Kiana"], 'Year': [8], 'Subject': ["English, Maths, Science"]},
    'id3': {'Name': ["Saeka"], 'Year': [8], 'Subject': ["English, Maths, Science"]},
    'id4': {'Name': ["Isfahan"], 'Year': [8], 'Subject': ["English, Maths, Science"]},
    'id5': {'Name': ["Saeka"], 'Year': [8], 'Subject': ["English, Maths, Science"]},
}

result = {}

for key, value in student_id.items():
    if value not in result.values():
        result[key] = value

print(result)