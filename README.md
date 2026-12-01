# CBSE Class 12 Computer Science (083) & Informatics Practices (065) — Python, Pandas & MySQL Practice (2026–27)

Short, exam-oriented **Python**, **Pandas** and **MySQL** practice programs for the **CBSE 2026–27** Class 12 syllabus. Every file runs as it is and follows the style of board questions. Maintained by [CSIP12](https://csip12.in), a free site for CBSE Class 11 & 12 CS and IP students.

---

## Syllabus and chapter notes

### Class 12 Computer Science (083) — 70 theory + 30 practical
* **Unit 1:** Computational Thinking and Programming – 2 *(40 marks)* — functions, exception handling, text, binary and CSV files, stack
* **Unit 2:** Computer Networks *(10 marks)*
* **Unit 3:** Database Management *(20 marks)* — SQL, `GROUP BY`, joins, Python–MySQL connectivity

Notes: [Class 12 Computer Science notes](https://csip12.in/notes/class-12-computer-science) · Programs: [Class 12 CS programs](https://csip12.in/programs/class-12-computer-science) · Syllabus: [CS (083) syllabus 2026–27](https://csip12.in/syllabus/class-12-computer-science)

### Class 12 Informatics Practices (065) — 70 theory + 30 practical
* **Unit 1:** Data Handling using Pandas and Data Visualization *(25 marks)*
* **Unit 2:** Database Query using SQL *(25 marks)*
* **Unit 3:** Introduction to Computer Networks *(10 marks)*
* **Unit 4:** Societal Impacts *(10 marks)*

Notes: [Class 12 IP notes](https://csip12.in/notes/class-12-informatics-practices) · Programs: [Class 12 IP programs](https://csip12.in/programs/class-12-informatics-practices) · Syllabus: [IP (065) syllabus 2026–27](https://csip12.in/syllabus/class-12-informatics-practices)

---

## Run the code in your browser

No Python or MySQL on your computer? Try these online:
* [Online Python compiler](https://csip12.in/compiler) (Python, NumPy, Pandas)
* [Online MySQL practice lab](https://csip12.in/sql-lab)

---

## Files

| File | Subject | Topic |
| :--- | :--- | :--- |
| [`cs-083/stack_operations.py`](cs-083/stack_operations.py) | CS | Push and pop on a stack (board pattern) |
| [`ip-065/pandas_dataframe_basics.py`](ip-065/pandas_dataframe_basics.py) | IP | DataFrame, new column, `loc` / `iloc`, filtering, CSV export |
| [`sql/cbse_mysql_practice.sql`](sql/cbse_mysql_practice.sql) | CS & IP | `CREATE TABLE`, `GROUP BY`, `HAVING`, equi-join |

---

## Quick exam reference

### Stack push and pop
```python
def push(stack, item):
    stack.append(item)

def pop(stack):
    if len(stack) == 0:
        return "Underflow"
    return stack.pop()
```

### WHERE vs HAVING
```sql
SELECT Dept, COUNT(*), AVG(Salary)
FROM Employee
WHERE Salary > 40000
GROUP BY Dept
HAVING COUNT(*) >= 2
ORDER BY AVG(Salary) DESC;
```
> `WHERE` filters rows **before** grouping. `HAVING` filters groups **after** `GROUP BY`.

---

## More practice
* [Previous-year solved board questions, chapter-wise](https://csip12.in/solved-questions)
* [CBSE sample and previous-year papers](https://csip12.in/resources)
* [CSIP12 Android app](https://play.google.com/store/apps/details?id=in.narayaninfo.csip12) — notes, quizzes and MCQs on your phone

---

## Contributing
Teachers and students are welcome to open an issue or a pull request with more board-style programs or SQL tables.

## License
[MIT](LICENSE)
