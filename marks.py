cur.execute(
    "INSERT INTO marks(student_id, subject, marks) VALUES(?,?,?)",
    (student_id, subject, marks)
)
