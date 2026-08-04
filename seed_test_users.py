import datetime
from app import create_app
from extensions import db, bcrypt
from models import User, EmployeeProfile, HealthRecord, SentimentLog

def seed_users():
    app = create_app()
    with app.app_context():
        print("Seeding test employees: Gowtham, Ganesh, Aditya, Prashanthi...")
        
        users_data = [
            {
                "email": "gowtham@wellness.com",
                "full_name": "Gowtham",
                "code": "EMP001",
                "designation": "Lead Analytics Engineer",
                "department": "Engineering",
                "phone": "+91 98765 43210",
                "location": "Bengaluru",
                "health": {
                    "height": 175.0, "weight": 68.5, "bmi": 22.4, "bmi_cat": "Normal",
                    "exercise": "Moderate", "ex_min": 180, "sleep": 8.0, "water": 3.0,
                    "bp_sys": 118, "bp_dia": 78, "hr": 68, "stress": "Low",
                    "smoke": "Never", "alcohol": "None", "attendance": "Present",
                    "score": 92, "risk": "Low"
                },
                "points": 450, "streak": 12,
                "tasks": ["💧 Hydration Goal", "🧘 Mindfulness Break", "🚶 10k Steps Walk", "💤 8h Restorative Sleep", "🥗 Healthy Lunch Routine"]
            },
            {
                "email": "ganesh@wellness.com",
                "full_name": "Ganesh",
                "code": "EMP002",
                "designation": "Senior Software Engineer",
                "department": "Engineering",
                "phone": "+91 98765 43211",
                "location": "Hyderabad",
                "health": {
                    "height": 178.0, "weight": 75.0, "bmi": 23.7, "bmi_cat": "Normal",
                    "exercise": "Moderate", "ex_min": 150, "sleep": 7.5, "water": 2.8,
                    "bp_sys": 120, "bp_dia": 80, "hr": 72, "stress": "Low",
                    "smoke": "Never", "alcohol": "Occasional", "attendance": "Present",
                    "score": 88, "risk": "Low"
                },
                "points": 380, "streak": 8,
                "tasks": ["💧 Hydration Goal", "🧘 Mindfulness Break", "🚶 8k Steps Walk", "💤 7.5h Restorative Sleep"]
            },
            {
                "email": "aditya@wellness.com",
                "full_name": "Aditya",
                "code": "EMP003",
                "designation": "Product Manager",
                "department": "Product & Design",
                "phone": "+91 98765 43212",
                "location": "Bengaluru",
                "health": {
                    "height": 172.0, "weight": 78.0, "bmi": 26.4, "bmi_cat": "Overweight",
                    "exercise": "Light", "ex_min": 110, "sleep": 6.8, "water": 2.2,
                    "bp_sys": 126, "bp_dia": 84, "hr": 76, "stress": "Medium",
                    "smoke": "Former", "alcohol": "Occasional", "attendance": "Present",
                    "score": 81, "risk": "Medium"
                },
                "points": 290, "streak": 5,
                "tasks": ["💧 Hydration Goal", "🧘 Ergonomic Stretch", "💤 7h Sleep Target"]
            },
            {
                "email": "prashanthi@wellness.com",
                "full_name": "Prashanthi",
                "code": "EMP004",
                "designation": "HR Wellness Specialist",
                "department": "Human Resources",
                "phone": "+91 98765 43213",
                "location": "Mumbai",
                "health": {
                    "height": 165.0, "weight": 58.0, "bmi": 21.3, "bmi_cat": "Normal",
                    "exercise": "Active", "ex_min": 210, "sleep": 8.2, "water": 3.2,
                    "bp_sys": 115, "bp_dia": 75, "hr": 65, "stress": "Low",
                    "smoke": "Never", "alcohol": "None", "attendance": "Present",
                    "score": 95, "risk": "Low"
                },
                "points": 520, "streak": 15,
                "tasks": ["💧 Hydration Goal", "🧘 Mindfulness Break", "🚶 10k Steps Walk", "💤 8h Restorative Sleep", "🥗 Green Smoothie Boost"]
            }
        ]

        today = datetime.date.today()

        for udata in users_data:
            user = User.query.filter_by(email=udata["email"]).first()
            if not user:
                pass_hash = bcrypt.generate_password_hash("Password@123").decode("utf-8")
                user = User(email=udata["email"], password_hash=pass_hash)
                db.session.add(user)
                db.session.commit()
                print(f"Created User: {udata['full_name']} ({udata['email']})")

            # EmployeeProfile
            profile = EmployeeProfile.query.filter_by(user_id=user.id).first()
            if not profile:
                profile = EmployeeProfile(
                    user_id=user.id,
                    full_name=udata["full_name"],
                    employee_code=udata["code"],
                    designation=udata["designation"],
                    department=udata["department"],
                    date_of_joining=datetime.date(2023, 1, 15),
                    phone=udata["phone"],
                    work_location=udata["location"]
                )
                db.session.add(profile)
            else:
                profile.full_name = udata["full_name"]
                profile.designation = udata["designation"]
                profile.department = udata["department"]

            # HealthRecord
            hdata = udata["health"]
            hrec = HealthRecord.query.filter_by(user_id=user.id, record_date=today).first()
            if not hrec:
                hrec = HealthRecord(
                    user_id=user.id,
                    record_date=today,
                    height_cm=hdata["height"],
                    weight_kg=hdata["weight"],
                    bmi=hdata["bmi"],
                    bmi_category=hdata["bmi_cat"],
                    exercise_frequency=hdata["exercise"],
                    exercise_minutes_per_week=hdata["ex_min"],
                    sleep_hours=hdata["sleep"],
                    water_intake_liters=hdata["water"],
                    bp_systolic=hdata["bp_sys"],
                    bp_diastolic=hdata["bp_dia"],
                    resting_heart_rate=hdata["hr"],
                    stress_level=hdata["stress"],
                    smoking_status=hdata["smoke"],
                    alcohol_consumption=hdata["alcohol"],
                    attendance_status=hdata["attendance"],
                    validation_status="valid",
                    health_score=hdata["score"],
                    risk_level=hdata["risk"]
                )
                db.session.add(hrec)

            # SentimentLog
            slog = SentimentLog.query.filter_by(user_id=user.id).first()
            if not slog:
                slog = SentimentLog(
                    user_id=user.id,
                    text_content=f"Had a productive day at work. Feeling great and motivated!",
                    sentiment_score=0.75,
                    sentiment_label="Positive",
                    stress_probability=15.0,
                    anxiety_probability=12.0,
                    burnout_probability=10.0,
                    detected_emotions='["Motivated", "Calm", "Happy"]'
                )
                db.session.add(slog)

            db.session.commit()

            # Populate user_points & user_streaks
            db.session.execute(
                db.text("""
                    INSERT INTO user_points (user_id, total_points, current_level, experience)
                    VALUES (:uid, :pts, 'Pro Tracker', :pts)
                    ON CONFLICT(user_id) DO UPDATE SET total_points=:pts, experience=:pts;
                """),
                {"uid": user.id, "pts": udata["points"]}
            )

            db.session.execute(
                db.text("""
                    INSERT INTO user_streaks (user_id, current_streak, best_streak, last_completed_date)
                    VALUES (:uid, :stk, :stk + 2, :today)
                    ON CONFLICT(user_id) DO UPDATE SET current_streak=:stk, best_streak=:stk + 2, last_completed_date=:today;
                """),
                {"uid": user.id, "stk": udata["streak"], "today": today.strftime("%Y-%m-%d")}
            )

            # Add completed tasks today
            for task_name in udata["tasks"]:
                existing_t = db.session.execute(
                    db.text("""
                        SELECT id FROM tracker_tasks
                        WHERE user_id = :uid AND task_name = :tname AND created_date = :today
                    """),
                    {"uid": user.id, "tname": task_name, "today": today.strftime("%Y-%m-%d")}
                ).fetchone()

                if not existing_t:
                    db.session.execute(
                        db.text("""
                            INSERT INTO tracker_tasks (user_id, task_name, task_category, status, created_date, completed_at)
                            VALUES (:uid, :tname, 'wellness', 'Completed', :today, CURRENT_TIMESTAMP)
                        """),
                        {"uid": user.id, "tname": task_name, "today": today.strftime("%Y-%m-%d")}
                    )

            db.session.commit()

        print("Successfully seeded employees: Prashanthi, Gowtham, Ganesh, and Aditya!")

if __name__ == "__main__":
    seed_users()
