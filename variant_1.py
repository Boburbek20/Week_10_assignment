def parse_grades(raw_data):
    grade_dict = {}
    for i in raw_data:
        n_name, n_subject, n_score = i.split(',')
        n_score = int(n_score)
        if n_subject not in grade_dict:
            grade_dict[n_subject] = []
        grade_dict[n_subject].append(n_score)
    return grade_dict
def print_averages(grade_dict):
    for subject, scores in grade_dict.items():
        avg = sum(scores) / len(scores)
        print(f"{subject} Average: {avg:.2f}")


raw_data = [
    "Alice,Math,85",
    "Bob,Physics,70",
    "Charlie,Math,90",
    "David,Chemistry,60",
    "Eve,Physics,88",
    "Frank,Math,75",
    "Grace,Chemistry,82",
    "Heidi,Physics,95"
]

grade_dict = parse_grades(raw_data)
print_averages(grade_dict)