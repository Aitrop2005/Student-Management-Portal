cur.execute(
    "INSERT INTO attendance(student_id, percentage) VALUES(?, ?)",
    (student_id, attendance)
)
