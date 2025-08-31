student_data = {
    'id1': {
        "name": ['sara'],
        "class": ["v"],
        "subject_interegation": ['english', 'math', 'science']
    },
    'id2': {
        "name": ['john'],
        "class": ["vi"],
        "subject_interegation": ['english', 'history', 'science']
    },
    'id3': {
        "name": ['mike'],
        "class": ["vii"],
        "subject_interegation": ['math', 'science', 'geography']
    },
    'id4': {
        "name": ['lisa'],
        "class": ["v"],
        "subject_interegation": ['english', 'math', 'art']
    }
}

result = {}
for key, value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)
