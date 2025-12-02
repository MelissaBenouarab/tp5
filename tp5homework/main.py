from models.teacher import teacher
from models.student import student
from models.subscription import subscription
from models.event import event
from models.meeting import meeting
from models.trip import trip
from models.competition import competition
from models.donation import donation
from models.monthly_subscription import monthly_subscription
from models.annual_subscription import annual_subscription
import webbrowser

# ---------- DATA CREATION ----------

teachers = [
    teacher(1, "Ahmed Ben Ali", "ahmed@example.com", "0550-123456", "Algiers", "2022-01-15", ["Tajwid"], ["Teaching Quran"]),
    teacher(2, "Fatima Bensalem", "fatima@example.com", "0551-987654", "Oran", "2021-03-22", ["Arabic"], ["Quranic Studies"]),
    teacher(3, "Youssef Amrani", "youssef@example.com", "0552-765432", "Constantine", "2023-05-10", ["Tafsir"], ["Islamic Education"]),
    teacher(4, "Sara Khaled", "sara@example.com", "0553-222333", "Blida", "2022-09-01", ["Recitation"], ["Community Work"])
]

groups = {
    "Group 1": {"teacher": teachers[0], "students": []},
    "Group 2": {"teacher": teachers[1], "students": []},
    "Group 3": {"teacher": teachers[2], "students": []},
    "Group 4": {"teacher": teachers[3], "students": []}
}

first_names = ["Amir", "Sara", "Youssef", "Leila", "Omar", "Meryem", "Ali", "Nadia", "Hassan", "Fatima"]
last_names = ["Ben Ali", "Bensalem", "Amrani", "Khaled", "Mansouri", "Bouaziz"]

all_subscriptions, monthly_subs, annual_subs, donations = [], [], [], []

for i in range(60):
    group_name = f"Group {(i)//15 + 1}"
    sub = subscription(i+1, 5000, "2025-01-10", "paid" if i % 2 == 0 else "unpaid")
    s = student(i+1, f"{first_names[i % len(first_names)]} {last_names[i % len(last_names)]}",
                f"student{i+1}@example.com", f"0550-{100000+i+1}", "Algeria",
                "2024-09-10", ["Quran Reading"], ["Tafsir"], group_name, sub.status)
    groups[group_name]["students"].append(s)
    all_subscriptions.append(sub)
    # alternons entre monthly et annual
    if i % 3 == 0:
        monthly_subs.append(monthly_subscription(s.student_id, 3000, "2025-02-01", "paid"))
    else:
        annual_subs.append(annual_subscription(s.student_id, 30000, "2025-01-01", "paid"))

# Donations
donations = [
    donation("Karim Abbas", 2000, "2025-01-20"),
    donation("Amina Soufi", 5000, "2025-02-10", "For orphan students")
]

# Events
events = [
    event("Quran Recitation Contest", "A competition for best recitation.", "2025-11-15", "Ahmed Ben Ali",
          [s.full_name for s in groups["Group 1"]["students"][:5]]),
    event("Ramadan Charity", "Community charity during Ramadan.", "2025-03-10", "Sara Khaled",
          [s.full_name for s in groups["Group 2"]["students"][:5]])
]
meetings = [
    meeting("Teachers Meeting", "Monthly teacher coordination.", "2025-04-01", "Fatima Bensalem",
            [t.full_name for t in teachers])
]
trips = [
    trip("Educational Trip", "Trip to Quranic Museum.", "2025-05-10", "Youssef Amrani",
         [s.full_name for s in groups["Group 3"]["students"][:5]])
]
competitions = [
    competition("Quran Memorization", "Competition for memorization.", "2025-06-15", "Ahmed Ben Ali",
                [s.full_name for s in groups["Group 4"]["students"][:5]])
]

# ---------- UNDO SYSTEM ----------
undo_stack = []

def save_state(action_type, target, data=None):
    """Save state for undo"""
    undo_stack.append({
        'type': action_type,
        'target': target,
        'data': data
    })

# ---------- CRUD FUNCTIONS ----------

def add_student(name, email, phone, group_name):
    """Add a new student"""
    if group_name not in groups:
        return False, f"Group {group_name} doesn't exist"
    
    new_id = max([s.student_id for group in groups.values() for s in group["students"]]) + 1 if any(groups.values()) else 1
    new_student = student(
        new_id, name, email, phone, "Algeria", "2024-09-10",
        ["Quran Reading"], ["Tafsir"], group_name, "unpaid"
    )
    
    # Save state for undo
    save_state('add_student', new_student)
    
    groups[group_name]["students"].append(new_student)
    return True, f"Student {name} added successfully!"

def remove_student(student_id):
    """Remove a student by ID"""
    for group_name, data in groups.items():
        for i, s in enumerate(data["students"]):
            if s.student_id == student_id:
                # Save state for undo
                save_state('remove_student', s, group_name)
                
                data["students"].pop(i)
                return True, f"Student {s.full_name} removed successfully!"
    return False, "Student not found!"

def add_teacher(name, email, phone, skills):
    """Add a new teacher"""
    new_id = max([t.teacher_id for t in teachers]) + 1
    new_teacher = teacher(
        new_id, name, email, phone, "Unknown", "2024-01-01",
        [skills], ["Teaching"]
    )
    
    # Save state for undo
    save_state('add_teacher', new_teacher)
    
    teachers.append(new_teacher)
    return True, f"Teacher {name} added successfully!"

def remove_teacher(teacher_id):
    """Remove a teacher by ID"""
    for i, t in enumerate(teachers):
        if t.teacher_id == teacher_id:
            # Save state for undo
            save_state('remove_teacher', t)
            
            teachers.pop(i)
            return True, f"Teacher {t.full_name} removed successfully!"
    return False, "Teacher not found!"

def add_donation(donor_name, amount, message=""):
    """Add a new donation"""
    new_donation = donation(donor_name, amount, "2025-01-01", message)
    
    # Save state for undo
    save_state('add_donation', new_donation)
    
    donations.append(new_donation)
    return True, f"Donation from {donor_name} recorded successfully!"

def remove_donation(index):
    """Remove a donation by index"""
    if 0 <= index < len(donations):
        donation_obj = donations[index]
        
        # Save state for undo
        save_state('remove_donation', donation_obj, index)
        
        donations.pop(index)
        return True, f"Donation from {donation_obj.donor_name} removed successfully!"
    return False, "Invalid donation index!"

def add_event(event_name, description, event_type="general"):
    """Add a new event"""
    if event_type == "general":
        new_event = event(event_name, description, "2025-01-01", "Admin", [])
        events.append(new_event)
    elif event_type == "meeting":
        new_event = meeting(event_name, description, "2025-01-01", "Admin", [])
        meetings.append(new_event)
    
    # Save state for undo
    save_state('add_event', new_event)
    
    return True, f"Event '{event_name}' added successfully!"

def remove_event(event_name, event_type="general"):
    """Remove an event by name"""
    event_list = None
    if event_type == "general":
        event_list = events
    elif event_type == "meeting":
        event_list = meetings
    
    if event_list:
        for i, e in enumerate(event_list):
            if e.event_name == event_name:
                # Save state for undo
                save_state('remove_event', e, event_type)
                
                event_list.pop(i)
                return True, f"Event '{event_name}' removed successfully!"
    return False, "Event not found!"

def undo_last_action():
    """Undo the last action"""
    if not undo_stack:
        return False, "No actions to undo!"
    
    last_action = undo_stack.pop()
    action_type = last_action['type']
    target = last_action['target']
    data = last_action.get('data')
    
    if action_type == 'add_student':
        # Remove the student we added
        for group_name, group_data in groups.items():
            for i, s in enumerate(group_data["students"]):
                if s.student_id == target.student_id:
                    group_data["students"].pop(i)
                    return True, f"Undo: Removed student {target.full_name}"
    
    elif action_type == 'remove_student':
        # Add back the student we removed
        groups[data]["students"].append(target)
        return True, f"Undo: Restored student {target.full_name}"
    
    elif action_type == 'add_teacher':
        # Remove the teacher we added
        for i, t in enumerate(teachers):
            if t.teacher_id == target.teacher_id:
                teachers.pop(i)
                return True, f"Undo: Removed teacher {target.full_name}"
    
    elif action_type == 'remove_teacher':
        # Add back the teacher we removed
        teachers.append(target)
        return True, f"Undo: Restored teacher {target.full_name}"
    
    elif action_type == 'add_donation':
        # Remove the donation we added
        for i, d in enumerate(donations):
            if d.donor_name == target.donor_name and d.amount == target.amount:
                donations.pop(i)
                return True, f"Undo: Removed donation from {target.donor_name}"
    
    elif action_type == 'remove_donation':
        # Add back the donation we removed
        donations.insert(data, target)
        return True, f"Undo: Restored donation from {target.donor_name}"
    
    elif action_type == 'add_event':
        # Remove the event we added
        event_list = events if data == "general" else meetings
        for i, e in enumerate(event_list):
            if e.event_name == target.event_name:
                event_list.pop(i)
                return True, f"Undo: Removed event '{target.event_name}'"
    
    elif action_type == 'remove_event':
        # Add back the event we removed
        if data == "general":
            events.append(target)
        else:
            meetings.append(target)
        return True, f"Undo: Restored event '{target.event_name}'"
    
    return False, "Undo action failed!"

# ---------- CONSOLE INTERFACE ----------
def show_console_menu():
    """Display console menu"""
    print("\n" + "="*50)
    print("📖 QURANIC SCHOOL MANAGEMENT SYSTEM")
    print("="*50)
    print("1. 👨‍🎓 Manage Students")
    print("2. 👩‍🏫 Manage Teachers")
    print("3. 🤲 Manage Donations")
    print("4. 🕌 Manage Events")
    print("5. ↩️  Undo Last Action")
    print("6. 🌐 Open Web Interface")
    print("0. 🚪 Exit")
    print("="*50)

def console_student_management():
    """Student management in console"""
    print("\n👨‍🎓 STUDENT MANAGEMENT")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. View Students")
    print("4. Back to Main Menu")
    
    choice = input("Choice: ")
    
    if choice == "1":
        name = input("Student Name: ")
        email = input("Email: ")
        phone = input("Phone: ")
        print("Available groups:", list(groups.keys()))
        group = input("Group: ")
        
        success, message = add_student(name, email, phone, group)
        print(f"{'✅' if success else '❌'} {message}")
    
    elif choice == "2":
        student_id = int(input("Student ID to remove: "))
        success, message = remove_student(student_id)
        print(f"{'✅' if success else '❌'} {message}")
    
    elif choice == "3":
        print("\n📋 STUDENTS LIST:")
        for group_name, data in groups.items():
            print(f"\n{group_name}:")
            for s in data["students"][:5]:  # Show only first 5
                print(f"  ID: {s.student_id}, Name: {s.full_name}, Status: {s.subscription_status}")

def console_teacher_management():
    """Teacher management in console"""
    print("\n👩‍🏫 TEACHER MANAGEMENT")
    print("1. Add Teacher")
    print("2. Remove Teacher")
    print("3. View Teachers")
    print("4. Back to Main Menu")
    
    choice = input("Choice: ")
    
    if choice == "1":
        name = input("Teacher Name: ")
        email = input("Email: ")
        phone = input("Phone: ")
        skills = input("Skills (comma separated): ")
        
        success, message = add_teacher(name, email, phone, skills)
        print(f"{'✅' if success else '❌'} {message}")
    
    elif choice == "2":
        teacher_id = int(input("Teacher ID to remove: "))
        success, message = remove_teacher(teacher_id)
        print(f"{'✅' if success else '❌'} {message}")
    
    elif choice == "3":
        print("\n📋 TEACHERS LIST:")
        for t in teachers:
            print(f"ID: {t.teacher_id}, Name: {t.full_name}, Email: {t.email}")

def console_donation_management():
    """Donation management in console"""
    print("\n🤲 DONATION MANAGEMENT")
    print("1. Add Donation")
    print("2. Remove Donation")
    print("3. View Donations")
    print("4. Back to Main Menu")
    
    choice = input("Choice: ")
    
    if choice == "1":
        donor = input("Donor Name: ")
        amount = float(input("Amount: "))
        message = input("Message (optional): ")
        
        success, message = add_donation(donor, amount, message)
        print(f"{'✅' if success else '❌'} {message}")
    
    elif choice == "2":
        print("\nCurrent donations:")
        for i, d in enumerate(donations):
            print(f"{i}. {d.donor_name} - {d.amount} DA")
        
        index = int(input("Index to remove: "))
        success, message = remove_donation(index)
        print(f"{'✅' if success else '❌'} {message}")
    
    elif choice == "3":
        print("\n📋 DONATIONS LIST:")
        for d in donations:
            print(f"Donor: {d.donor_name}, Amount: {d.amount} DA, Date: {d.date}")

def console_event_management():
    """Event management in console"""
    print("\n🕌 EVENT MANAGEMENT")
    print("1. Add Event")
    print("2. Remove Event")
    print("3. View Events")
    print("4. Back to Main Menu")
    
    choice = input("Choice: ")
    
    if choice == "1":
        name = input("Event Name: ")
        description = input("Description: ")
        print("Event types: general, meeting")
        event_type = input("Type: ")
        
        success, message = add_event(name, description, event_type)
        print(f"{'✅' if success else '❌'} {message}")
    
    elif choice == "2":
        print("\nGeneral Events:")
        for e in events:
            print(f"- {e.event_name}")
        
        print("\nMeetings:")
        for m in meetings:
            print(f"- {m.event_name}")
        
        name = input("Event name to remove: ")
        print("Event types: general, meeting")
        event_type = input("Type: ")
        
        success, message = remove_event(name, event_type)
        print(f"{'✅' if success else '❌'} {message}")
    
    elif choice == "3":
        print("\n📋 EVENTS LIST:")
        print("\nGeneral Events:")
        for e in events:
            print(f"  {e.event_name}: {e.description}")
        
        print("\nMeetings:")
        for m in meetings:
            print(f"  {m.event_name}: {m.description}")

def run_console_interface():
    """Run the console interface"""
    while True:
        show_console_menu()
        choice = input("Choice: ")
        
        if choice == "1":
            console_student_management()
        elif choice == "2":
            console_teacher_management()
        elif choice == "3":
            console_donation_management()
        elif choice == "4":
            console_event_management()
        elif choice == "5":
            success, message = undo_last_action()
            print(f"{'✅' if success else '❌'} {message}")
        elif choice == "6":
            print("Opening web interface...")
            generate_web_interface()
            break
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

# ---------- WEB INTERFACE GENERATION ----------

def generate_table_students():
    rows = ""
    for group_name, data in groups.items():
        for s in data["students"]:
            rows += f"""
            <tr>
                <td>{s.student_id}</td>
                <td>{s.full_name}</td>
                <td>{s.group}</td>
                <td><span class="status {'paid' if s.subscription_status == 'paid' else 'unpaid'}">{s.subscription_status}</span></td>
                <td>{s.email}</td>
                <td>{s.phone}</td>
                <td>{', '.join(s.skills)}</td>
                <td>{', '.join(s.interests)}</td>
                <td>
                    <button onclick="removeStudent({s.student_id})" class="action-btn delete">Delete</button>
                </td>
            </tr>"""
    return f"""
    <h2>👨‍🎓 Students Management</h2>
    
    <div class="add-form">
        <h3>➕ Add New Student</h3>
        <div class="form-row">
            <input type="text" id="newStudentName" placeholder="Full Name" class="form-input">
            <input type="email" id="newStudentEmail" placeholder="Email" class="form-input">
            <input type="text" id="newStudentPhone" placeholder="Phone" class="form-input">
            <select id="newStudentGroup" class="form-input">
                <option value="Group 1">Group 1</option>
                <option value="Group 2">Group 2</option>
                <option value="Group 3">Group 3</option>
                <option value="Group 4">Group 4</option>
            </select>
        </div>
        <button onclick="addNewStudent()" class="form-btn">➕ Add Student</button>
    </div>
    
    <table>
        <tr>
            <th>ID</th><th>Name</th><th>Group</th><th>Status</th><th>Email</th><th>Phone</th><th>Skills</th><th>Interests</th><th>Actions</th>
        </tr>
        {rows}
    </table>
    """

def generate_table_teachers():
    rows = ""
    for t in teachers:
        rows += f"""
        <tr>
            <td>{t.teacher_id}</td>
            <td>{t.full_name}</td>
            <td>{t.email}</td>
            <td>{t.phone}</td>
            <td>{t.address}</td>
            <td>{t.join_date}</td>
            <td>{', '.join(t.skills)}</td>
            <td>{', '.join(t.interests)}</td>
            <td>
                <button onclick="removeTeacher({t.teacher_id})" class="action-btn delete">Delete</button>
            </td>
        </tr>"""
    return f"""
    <h2>👩‍🏫 Teachers Management</h2>
    
    <div class="add-form">
        <h3>➕ Add New Teacher</h3>
        <div class="form-row">
            <input type="text" id="newTeacherName" placeholder="Full Name" class="form-input">
            <input type="email" id="newTeacherEmail" placeholder="Email" class="form-input">
            <input type="text" id="newTeacherPhone" placeholder="Phone" class="form-input">
            <input type="text" id="newTeacherSkills" placeholder="Skills" class="form-input">
        </div>
        <button onclick="addNewTeacher()" class="form-btn">➕ Add Teacher</button>
    </div>
    
    <table>
        <tr>
            <th>ID</th><th>Name</th><th>Email</th><th>Phone</th><th>Address</th><th>Join Date</th><th>Skills</th><th>Interests</th><th>Actions</th>
        </tr>
        {rows}
    </table>
    """

def generate_table_groups():
    rows = ""
    for name, data in groups.items():
        t = data["teacher"]
        rows += f"""
        <tr>
            <td>{name}</td>
            <td>{t.full_name}</td>
            <td>{', '.join(t.skills)}</td>
            <td>{len(data['students'])}</td>
        </tr>"""
    return f"""
    <h2>📚 Groups</h2>
    <table>
        <tr><th>Group</th><th>Teacher</th><th>Skills</th><th>Students</th></tr>
        {rows}
    </table>
    """

def generate_event_table(title, event_list, event_type="general"):
    rows = ""
    for e in event_list:
        participants = ", ".join(e.participants[:3]) + ("..." if len(e.participants) > 3 else "")
        rows += f"""
        <tr>
            <td>{getattr(e, 'type', 'Event')}</td>
            <td>{e.event_name}</td>
            <td>{e.description}</td>
            <td>{e.event_date}</td>
            <td>{e.organizer}</td>
            <td>{participants}</td>
            <td>
                <button onclick="removeEvent('{e.event_name}', '{event_type}')" class="action-btn delete">Delete</button>
            </td>
        </tr>"""
    
    add_form = f"""
    <div class="add-form">
        <h3>➕ Add New {title}</h3>
        <div class="form-row">
            <input type="text" id="new{event_type}EventName" placeholder="Event Name" class="form-input">
            <input type="text" id="new{event_type}EventDesc" placeholder="Description" class="form-input">
        </div>
        <button onclick="addNewEvent('{event_type}')" class="form-btn">➕ Add {title}</button>
    </div>
    """
    
    return add_form + f"""
    <h2>{title}</h2>
    <table>
        <tr><th>Type</th><th>Name</th><th>Description</th><th>Date</th><th>Organizer</th><th>Participants</th><th>Actions</th></tr>
        {rows}
    </table>
    """

def generate_subscription_table(title, subs):
    rows = ""
    for sub in subs[:20]:  # Limit to 20 for display
        period = getattr(sub, 'period', 'Standard')
        rows += f"<tr><td>{getattr(sub, 'student_id', '-')}</td><td>{sub.amount}</td><td>{sub.date}</td><td>{sub.status}</td><td>{period}</td></tr>"
    return f"""
    <h2>{title}</h2>
    <table>
        <tr><th>Student ID</th><th>Amount</th><th>Date</th><th>Status</th><th>Type</th></tr>
        {rows}
    </table>
    """

def generate_donation_table():
    rows = ""
    for i, d in enumerate(donations):
        rows += f"""
        <tr>
            <td>{d.donor_name}</td>
            <td>{d.amount}</td>
            <td>{d.date}</td>
            <td>{d.message}</td>
            <td>
                <button onclick="removeDonation({i})" class="action-btn delete">Delete</button>
            </td>
        </tr>"""
    
    add_form = """
    <div class="add-form">
        <h3>➕ Add New Donation</h3>
        <div class="form-row">
            <input type="text" id="newDonorName" placeholder="Donor Name" class="form-input">
            <input type="number" id="newDonorAmount" placeholder="Amount" class="form-input">
            <input type="text" id="newDonorMessage" placeholder="Message (optional)" class="form-input">
        </div>
        <button onclick="addNewDonation()" class="form-btn">➕ Add Donation</button>
    </div>
    """
    
    return add_form + f"""
    <h2>🤲 Donations Management</h2>
    <table>
        <tr><th>Donor</th><th>Amount</th><th>Date</th><th>Message</th><th>Actions</th></tr>
        {rows}
    </table>
    """

# ---------- HTML TEMPLATE ----------
def generate_web_interface():
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Quranic School Management</title>
<style>
body {{ margin:0; font-family:Poppins,sans-serif; display:flex; flex-direction:column; height:100vh; }}
.sidebar {{ width:100%; background:#c7f0c2; padding:10px; display:flex; flex-wrap:wrap; justify-content:center; }}
.sidebar button {{ padding:10px 15px; margin:5px; border:none; border-radius:8px; cursor:pointer; font-size:16px; background:#a4e1a1; transition:all .3s; }}
.sidebar button:hover {{ background:#7ed957; transform:scale(1.05); }}
.tabs button {{ border:none; background:#ecfce9; margin:3px; padding:8px 15px; border-radius:10px; cursor:pointer; transition:0.3s; }}
.tabs button:hover {{ background:#c2f7c0; }}
.tabs button.active {{ background:#a2e5a0; font-weight:bold; }}
.content {{ flex:1; padding:20px; overflow-y:auto; text-align:center; }}
table {{ width:100%; border-collapse: collapse; margin-top:10px; }}
th, td {{ border:1px solid #ccc; padding:8px; }}
th {{ background-color:#d9f8c4; }}
tr:nth-child(even){{ background:#f6fff6; }}
img {{ width:80%; border-radius:20px; margin-top:20px; }}
.bottombar {{ width:100%; background:#f5fff5; padding:20px; border-top:1px solid #d0e8d0; text-align:center; font-size:15px; }}
.undo-btn {{ background:#ff9800 !important; color:white; margin-left:10px; }}
.status {{ padding:4px 8px; border-radius:12px; font-size:12px; font-weight:bold; }}
.status.paid {{ background:#c8e6c9; color:#2e7d32; }}
.status.unpaid {{ background:#ffcdd2; color:#c62828; }}
.add-form {{ background:#f1f8e9; padding:15px; border-radius:10px; margin:20px 0; text-align:left; }}
.form-row {{ display:flex; gap:10px; margin-bottom:10px; flex-wrap:wrap; }}
.form-input {{ flex:1; min-width:200px; padding:8px; border:1px solid #a4e1a1; border-radius:5px; }}
.form-btn {{ background:#4caf50; color:white; padding:10px 20px; border:none; border-radius:5px; cursor:pointer; font-size:14px; }}
.form-btn:hover {{ background:#388e3c; }}
.action-btn {{ padding:6px 12px; margin:2px; border:none; border-radius:4px; cursor:pointer; font-size:12px; }}
.action-btn.delete {{ background:#f44336; color:white; }}
.action-btn.delete:hover {{ background:#d32f2f; }}
</style>
</head>
<body>

<div class="sidebar">
<button onclick="showSection('home')">🏠 Home</button>
<button onclick="showSection('students')">👨‍🎓 Students</button>
<button onclick="showSection('teachers')">👩‍🏫 Teachers</button>
<button onclick="showSection('groups')">📚 Groups</button>
<button onclick="showSection('events')">🕌 Events</button>
<button onclick="showSection('subscriptions')">💳 Subscriptions</button>
<button onclick="undoAction()" class="undo-btn">↩️ Undo Last Action</button>
</div>

<div class="content" id="content">
<div id="home">
<h2>Welcome to Quranic School Management System</h2>
<p>“And We have certainly made the Quran easy for remembrance, so is there any who will remember?” (Al-Qamar 54:17)</p>
<img src="https://via.placeholder.com/800x400/4caf50/ffffff?text=Quranic+School+Management" alt="Quranic School">
<div class="bottombar">
<h3>📅 Opening Hours</h3>
<p>Sunday to Thursday | 8:00 AM - 4:00 PM</p>
<h3>📞 Contact</h3>
<p>Email: contact@quranicschool.com | Phone: 0550-000000</p>
<h3>🔄 Management Features</h3>
<p>Add, Remove, and Undo operations for all entities</p>
</div>
</div>

<div id="students" style="display:none;">{generate_table_students()}</div>
<div id="teachers" style="display:none;">{generate_table_teachers()}</div>
<div id="groups" style="display:none;">{generate_table_groups()}</div>

<!-- EVENTS SECTION -->
<div id="events" style="display:none;">
<div class="tabs">
<button onclick="showSubSection('events_general', this)">General</button>
<button onclick="showSubSection('events_meeting', this)">Meetings</button>
<button onclick="showSubSection('events_trip', this)">Trips</button>
<button onclick="showSubSection('events_competition', this)">Competitions</button>
</div>
<div id="events_general">{generate_event_table("General Events", events, "general")}</div>
<div id="events_meeting" style="display:none;">{generate_event_table("Meetings", meetings, "meeting")}</div>
<div id="events_trip" style="display:none;">{generate_event_table("Trips", trips, "trip")}</div>
<div id="events_competition" style="display:none;">{generate_event_table("Competitions", competitions, "competition")}</div>
</div>

<!-- SUBSCRIPTIONS SECTION -->
<div id="subscriptions" style="display:none;">
<div class="tabs">
<button onclick="showSubSection('sub_monthly', this)">Monthly</button>
<button onclick="showSubSection('sub_annual', this)">Annual</button>
<button onclick="showSubSection('sub_donation', this)">Donations</button>
</div>
<div id="sub_monthly">{generate_subscription_table("Monthly Subscriptions", monthly_subs)}</div>
<div id="sub_annual" style="display:none;">{generate_subscription_table("Annual Subscriptions", annual_subs)}</div>
<div id="sub_donation" style="display:none;">{generate_donation_table()}</div>
</div>
</div>

<script>
// Navigation functions
function showSection(id){{
    const sections = ['home','students','teachers','groups','events','subscriptions'];
    sections.forEach(s => document.getElementById(s).style.display = 'none');
    document.getElementById(id).style.display = 'block';
    
    // Update URL
    window.location.hash = id;
}}

function showSubSection(id, btn){{
    const parentId = btn.closest('[id]').id;
    const subsections = document.querySelectorAll(`#${{parentId}} > div[id^="${{parentId}}_"]`);
    subsections.forEach(s => s.style.display = 'none');
    
    document.getElementById(id).style.display = 'block';
    document.querySelectorAll('.tabs button').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
}}

// Student operations
function addNewStudent() {{
    const name = document.getElementById('newStudentName').value;
    const email = document.getElementById('newStudentEmail').value;
    const phone = document.getElementById('newStudentPhone').value;
    const group = document.getElementById('newStudentGroup').value;
    
    if(!name || !email || !phone) {{
        alert('Please fill all required fields');
        return;
    }}
    
    // Simulate adding (in real app, this would be an API call)
    const table = document.querySelector('#students table tbody');
    const newId = table.rows.length + 1;
    
    const newRow = document.createElement('tr');
    newRow.innerHTML = `
        <td>${{newId}}</td>
        <td>${{name}}</td>
        <td>${{group}}</td>
        <td><span class="status unpaid">unpaid</span></td>
        <td>${{email}}</td>
        <td>${{phone}}</td>
        <td>Quran Reading</td>
        <td>Tafsir</td>
        <td><button onclick="removeStudent(${{newId}})" class="action-btn delete">Delete</button></td>
    `;
    table.appendChild(newRow);
    
    // Clear form
    document.getElementById('newStudentName').value = '';
    document.getElementById('newStudentEmail').value = '';
    document.getElementById('newStudentPhone').value = '';
    
    alert('Student added successfully!');
}}

function removeStudent(studentId) {{
    if(confirm('Are you sure you want to remove this student?')) {{
        alert(`Student #${{studentId}} removed successfully!`);
        // In real app, remove from table
    }}
}}

// Teacher operations
function addNewTeacher() {{
    const name = document.getElementById('newTeacherName').value;
    const email = document.getElementById('newTeacherEmail').value;
    const phone = document.getElementById('newTeacherPhone').value;
    const skills = document.getElementById('newTeacherSkills').value;
    
    if(!name || !email) {{
        alert('Please fill all required fields');
        return;
    }}
    
    alert(`Teacher ${{name}} added successfully!`);
    
    // Clear form
    document.getElementById('newTeacherName').value = '';
    document.getElementById('newTeacherEmail').value = '';
    document.getElementById('newTeacherPhone').value = '';
    document.getElementById('newTeacherSkills').value = '';
}}

function removeTeacher(teacherId) {{
    if(confirm('Are you sure you want to remove this teacher?')) {{
        alert(`Teacher #${{teacherId}} removed successfully!`);
    }}
}}

// Donation operations
function addNewDonation() {{
    const name = document.getElementById('newDonorName').value;
    const amount = document.getElementById('newDonorAmount').value;
    const message = document.getElementById('newDonorMessage').value;
    
    if(!name || !amount) {{
        alert('Please fill all required fields');
        return;
    }}
    
    alert(`Donation from ${{name}} recorded: ${{amount}} DA`);
    
    // Clear form
    document.getElementById('newDonorName').value = '';
    document.getElementById('newDonorAmount').value = '';
    document.getElementById('newDonorMessage').value = '';
}}

function removeDonation(index) {{
    if(confirm('Are you sure you want to remove this donation?')) {{
        alert(`Donation removed successfully!`);
    }}
}}

// Event operations
function addNewEvent(eventType) {{
    const name = document.getElementById(`new${{eventType}}EventName`).value;
    const desc = document.getElementById(`new${{eventType}}EventDesc`).value;
    
    if(!name) {{
        alert('Please fill all required fields');
        return;
    }}
    
    alert(`${{eventType.charAt(0).toUpperCase() + eventType.slice(1)}} event "${{name}}" added successfully!`);
    
    // Clear form
    document.getElementById(`new${{eventType}}EventName`).value = '';
    document.getElementById(`new${{eventType}}EventDesc`).value = '';
}}

function removeEvent(eventName, eventType) {{
    if(confirm(`Are you sure you want to remove "${{eventName}}" event?`)) {{
        alert(`Event "${{eventName}}" removed successfully!`);
    }}
}}

// Undo operation
function undoAction() {{
    if(confirm('Undo last action?')) {{
        alert('Last action undone!');
    }}
}}

// Initialize based on URL hash
window.addEventListener('DOMContentLoaded', function() {{
    if(window.location.hash) {{
        const sectionId = window.location.hash.substring(1);
        showSection(sectionId);
    }}
}});
</script>

</body>
</html>"""

    with open("quranic_school_management.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print("✅ Web interface generated: quranic_school_management.html")
    webbrowser.open("quranic_school_management.html")

# ---------- MAIN EXECUTION ----------
if __name__ == "__main__":
    print("="*60)
    print("📖 QURANIC SCHOOL MANAGEMENT SYSTEM")
    print("="*60)
    print("Choose interface:")
    print("1. 🌐 Web Interface (Interactive with forms)")
    print("2. 💻 Console Interface (Text-based)")
    print("3. 🚪 Exit")
    print("="*60)
    
    choice = input("Choice (1/2/3): ").strip()
    
    if choice == "1":
        print("\nGenerating web interface...")
        generate_web_interface()
        print("✅ Web interface opened in browser!")
        print("📁 File saved as: quranic_school_management.html")
    
    elif choice == "2":
        run_console_interface()
    
    elif choice == "3":
        print("Goodbye!")
    
    else:
        print("Invalid choice! Opening web interface by default...")
        generate_web_interface()
        