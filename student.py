cur.execute(
    "SELECT * FROM students WHERE name LIKE ?",
    ('%' + name + '%',)
)
