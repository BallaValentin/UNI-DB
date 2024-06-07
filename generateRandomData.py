import random
from pymongo import MongoClient

last_names = [
    "Smith", "Johnson", "Brown", "Taylor", "Anderson", "Thomas", "Jackson", "White", "Harris", "Martin",
    "Thompson", "Garcia", "Martinez", "Robinson", "Clark", "Rodriguez", "Lewis", "Lee", "Walker", "Hall",
    "Allen", "Young", "Hernandez", "King", "Wright", "Lopez", "Hill", "Scott", "Green", "Adams",
    "Baker", "Gonzalez", "Nelson", "Carter", "Mitchell", "Perez", "Roberts", "Turner", "Phillips", "Campbell",
    "Parker", "Evans", "Edwards", "Collins", "Stewart", "Sanchez", "Morris", "Rogers", "Reed", "Cook",
    "Morgan", "Bell", "Murphy", "Bailey", "Rivera", "Cooper", "Richardson", "Cox", "Howard", "Ward",
    "Torres", "Peterson", "Gray", "Ramirez", "James", "Watson", "Brooks", "Kelly", "Sanders", "Price",
    "Bennett", "Wood", "Barnes", "Ross", "Henderson", "Coleman", "Jenkins", "Perry", "Powell", "Long",
    "Patterson", "Hughes", "Flores", "Washington", "Butler", "Simmons", "Foster", "Gonzales", "Bryant", "Alexander",
    "Russell", "Griffin", "Diaz", "Hayes", "Myers", "Ford", "Hamilton", "Graham", "Sullivan", "Wallace",
    "Woods", "Cole", "West", "Jordan", "Owens", "Reynolds", "Fisher", "Ellis", "Harrison", "Gibson",
    "Mcdonald", "Cruz", "Marshall", "Ortiz", "Gomez", "Murray", "Freeman", "Wells", "Webb", "Simpson",
]

first_names = [
    "James", "Mary", "Robert", "Patricia", "John", "Jennifer", "Michael", "Linda", "William", "Elizabeth",
    "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen",
    "Christopher", "Nancy", "Daniel", "Margaret", "Matthew", "Lisa", "Anthony", "Betty", "Mark", "Dorothy",
    "Donald", "Sandra", "Steven", "Ashley", "Paul", "Kimberly", "Andrew", "Donna", "Joshua", "Emily",
    "Kenneth", "Michelle", "Kevin", "Carol", "Brian", "Amanda", "George", "Melissa", "Edward", "Deborah",
    "Ronald", "Stephanie", "Timothy", "Rebecca", "Jason", "Laura", "Jeffrey", "Sharon", "Ryan", "Cynthia",
    "Jacob", "Kathleen", "Gary", "Amy", "Nicholas", "Shirley", "Eric", "Angela", "Jonathan", "Helen",
    "Stephen", "Anna", "Larry", "Brenda", "Justin", "Pamela", "Scott", "Nicole", "Brandon", "Emma",
    "Benjamin", "Samantha", "Samuel", "Katherine", "Gregory", "Christine", "Frank", "Debra", "Alexander", "Rachel",
    "Raymond", "Catherine", "Patrick", "Carolyn", "Jack", "Janet", "Dennis", "Ruth", "Jerry", "Maria",
    "Tyler", "Heather", "Aaron", "Diane", "Henry", "Virginia", "Douglas", "Julie", "Peter", "Joyce",
    "Jose", "Victoria", "Adam", "Olivia", "Zachary", "Kelly", "Nathan", "Christina", "Walter", "Lauren",
]

job_titles = [
    "Manager", "Engineer", "Technician", "Analyst", "Supervisor", "Coordinator", "Administrator", "Consultant", "Specialist", "Director",
    "Executive", "Assistant", "Officer", "Advisor", "Representative", "Designer", "Architect", "Planner", "Developer", "Inspector",
    "Strategist", "Operator", "Manager", "Engineer", "Technician", "Analyst", "Supervisor", "Coordinator", "Administrator", "Consultant",
    "Specialist", "Director", "Executive", "Assistant", "Officer", "Advisor", "Representative", "Designer", "Architect", "Planner",
    "Developer", "Inspector", "Strategist", "Operator", "Manager", "Engineer", "Technician", "Analyst", "Supervisor", "Coordinator",
    "Administrator", "Consultant", "Specialist", "Director", "Executive", "Assistant", "Officer", "Advisor", "Representative", "Designer",
    "Architect", "Planner", "Developer", "Inspector", "Strategist", "Operator", "Manager", "Engineer", "Technician", "Analyst",
]

salaries = [1000, 1200, 1500, 1700, 2000, 2200, 2500, 2800, 3500, 5000, 10000]

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017")
db = client.Employment3
employees_collection = db.Employees3

# Generate and insert 100000 records
for i in range(100000):
    r1 = random.randint(0, len(last_names) - 1)
    r2 = random.randint(0, len(first_names) - 1)
    r3 = random.randint(0, len(job_titles) - 1)
    r4 = random.randint(0, len(salaries) - 1)
    employee = {
        "_id": i + 1,
        "value": f"{job_titles[r3]}#{first_names[r2]} {last_names[r1]}#{salaries[r4]}"
    }
    # print(employee)
    employees_collection.insert_one(employee)

print("100000 records have been inserted into the Employees collection.")
