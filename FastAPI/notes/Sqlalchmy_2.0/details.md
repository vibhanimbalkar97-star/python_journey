SQLAlchemy has two commonly used query styles:

1. **Old style (SQLAlchemy 1.x):** Uses `db.query()`.
2. **New style (SQLAlchemy 2.0):** Uses `select()` with `db.execute()` or `db.scalars()`.

For new FastAPI projects and interviews, focus mainly on **SQLAlchemy 2.0**. However, understand the old style because many existing projects still use it.

# **Table 1: SQLAlchemy old vs new queries (most used)**

| Operation               | Old version (1.x)                                                              | New version (2.0)                                                                       | Purpose                          |
| ----------------------- | ------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- | -------------------------------- |
| Get all records         | `db.query(Student).all()`                                                      | `db.scalars(select(Student)).all()`                                                     | Fetch all records                |
| Get first record        | `db.query(Student).first()`                                                    | `db.scalars(select(Student)).first()`                                                   | Fetch first matching record      |
| Get by ID               | `db.query(Student).get(1)`                                                     | `db.get(Student, 1)`                                                                    | Fetch record by primary key      |
| Filter records          | `db.query(Student).filter(Student.age > 18).all()`                             | `db.scalars(select(Student).where(Student.age > 18)).all()`                             | Fetch records matching condition |
| Filter by exact value   | `db.query(Student).filter(Student.course == "Python").all()`                   | `db.scalars(select(Student).where(Student.course == "Python")).all()`                   | Match exact value                |
| Multiple conditions AND | `db.query(Student).filter(Student.age > 18, Student.course == "Python").all()` | `db.scalars(select(Student).where(Student.age > 18, Student.course == "Python")).all()` | Both conditions must match       |
| OR condition            | `db.query(Student).filter(or_(Student.age > 18, Student.age == 18)).all()`     | `db.scalars(select(Student).where(or_(Student.age > 18, Student.age == 18))).all()`     | Either condition can match       |
| Search text             | `db.query(Student).filter(Student.name.ilike("%rahul%")).all()`                | `db.scalars(select(Student).where(Student.name.ilike("%rahul%"))).all()`                | Search partial text              |
| Sort ascending          | `db.query(Student).order_by(Student.age.asc()).all()`                          | `db.scalars(select(Student).order_by(Student.age.asc())).all()`                         | Sort low to high                 |
| Sort descending         | `db.query(Student).order_by(Student.age.desc()).all()`                         | `db.scalars(select(Student).order_by(Student.age.desc())).all()`                        | Sort high to low                 |
| Limit records           | `db.query(Student).limit(5).all()`                                             | `db.scalars(select(Student).limit(5)).all()`                                            | Get only 5 records               |
| Offset                  | `db.query(Student).offset(5).all()`                                            | `db.scalars(select(Student).offset(5)).all()`                                           | Skip first 5 records             |
| Count records           | `db.query(Student).count()`                                                    | `db.scalar(select(func.count()).select_from(Student))`                                  | Count total records              |
| Check existence         | `db.query(Student).filter(Student.name == "Rahul").first()`                    | `db.scalar(select(exists().where(Student.name == "Rahul")))`                            | Check whether record exists      |
| Delete record           | `db.query(Student).filter(Student.id == 1).delete()`                           | `db.delete(student)`                                                                    | Delete an ORM object             |
| Update record           | `db.query(Student).filter(Student.id == 1).update({"age": 25})`                | `student.age = 25`                                                                      | Update an ORM object             |

**Important:** In SQLAlchemy 2.0, `db.get(Student, 1)` is the preferred way to retrieve a record using its primary key. For normal filtering, use `select()` and `where()`.

# **Table 2: SQLAlchemy 2.0 vs SQL queries**

Understand how SQLAlchemy ORM code translates into SQL database queries.

| Operation        | SQLAlchemy 2.0                                         | SQL query                                         |
| ---------------- | ------------------------------------------------------ | ------------------------------------------------- |
| Get all          | `select(Student)`                                      | `SELECT * FROM students;`                         |
| Get by ID        | `select(Student).where(Student.id == 1)`               | `SELECT * FROM students WHERE id = 1;`            |
| Filter by age    | `select(Student).where(Student.age > 18)`              | `SELECT * FROM students WHERE age > 18;`          |
| Filter by course | `select(Student).where(Student.course == "Python")`    | `SELECT * FROM students WHERE course = 'Python';` |
| AND condition    | `.where(Student.age > 18, Student.course == "Python")` | `WHERE age > 18 AND course = 'Python'`            |
| OR condition     | `.where(or_(Student.age > 18, Student.age == 18))`     | `WHERE age > 18 OR age = 18`                      |
| Search           | `.where(Student.name.ilike("%rahul%"))`                | `WHERE name ILIKE '%rahul%'`                      |
| Sort             | `.order_by(Student.age.desc())`                        | `ORDER BY age DESC`                               |
| Limit            | `.limit(5)`                                            | `LIMIT 5`                                         |
| Offset           | `.offset(5)`                                           | `OFFSET 5`                                        |
| Count            | `select(func.count()).select_from(Student)`            | `SELECT COUNT(*) FROM students;`                  |
| Insert           | `db.add(student)`                                      | `INSERT INTO students ...`                        |
| Update           | `student.age = 25`                                     | `UPDATE students SET age = 25 ...`                |
| Delete           | `db.delete(student)`                                   | `DELETE FROM students WHERE id = 1;`              |

Note: SQLAlchemy generates and executes the actual SQL when you execute or commit the relevant operation.

# **Table 3: SQLAlchemy 2.0 practical examples**

Assume we have a `Student` table with these fields:

| id | name    | age | course |
| -- | ------- | --- | ------ |
| 1  | Rahul   | 22  | Python |
| 2  | Kareena | 23  | HTML   |
| 3  | Amit    | 19  | Python |
| 4  | Priya   | 25  | React  |

First, import:

```python
from sqlalchemy import select, or_, and_, func, exists
```

Assume `db` is your SQLAlchemy session.

| No. | Requirement             | SQLAlchemy 2.0 code                                                                                              | Explanation                  |
| --- | ----------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| 1   | Get all students        | `students = db.scalars(select(Student)).all()`                                                                   | Fetch all student objects    |
| 2   | Get one student         | `student = db.scalars(select(Student).where(Student.id == 1)).first()`                                           | Fetch first matching student |
| 3   | Get by primary key      | `student = db.get(Student, 1)`                                                                                   | Fetch student with ID 1      |
| 4   | Filter Python students  | `students = db.scalars(select(Student).where(Student.course == "Python")).all()`                                 | Fetch Python students        |
| 5   | Age greater than 20     | `students = db.scalars(select(Student).where(Student.age > 20)).all()`                                           | Fetch students older than 20 |
| 6   | Multiple AND conditions | `students = db.scalars(select(Student).where(and_(Student.age > 20, Student.course == "Python"))).all()`         | Both conditions must match   |
| 7   | Multiple OR conditions  | `students = db.scalars(select(Student).where(or_(Student.course == "Python", Student.course == "React"))).all()` | Either condition can match   |
| 8   | Partial name search     | `students = db.scalars(select(Student).where(Student.name.ilike("%rah%"))).all()`                                | Find names containing rah    |
| 9   | Ascending order         | `students = db.scalars(select(Student).order_by(Student.age.asc())).all()`                                       | Sort by age ascending        |
| 10  | Descending order        | `students = db.scalars(select(Student).order_by(Student.age.desc())).all()`                                      | Sort by age descending       |
| 11  | First 2 students        | `students = db.scalars(select(Student).limit(2)).all()`                                                          | Fetch only 2 records         |
| 12  | Skip first 2            | `students = db.scalars(select(Student).offset(2)).all()`                                                         | Skip first 2 records         |
| 13  | Pagination              | `students = db.scalars(select(Student).offset(0).limit(10)).all()`                                               | Fetch first page of 10       |
| 14  | Count students          | `total = db.scalar(select(func.count()).select_from(Student))`                                                   | Get total student count      |
| 15  | Check existence         | `exists_student = db.scalar(select(exists().where(Student.name == "Rahul")))`                                    | Returns True or False        |

## **Table 4: Insert, Update and Delete (SQLAlchemy 2.0)**

These are especially important for FastAPI CRUD interviews.

| Operation      | Code                                                       | Purpose                        |
| -------------- | ---------------------------------------------------------- | ------------------------------ |
| Create object  | `student = Student(name="Rahul", age=22, course="Python")` | Create Python ORM object       |
| Add object     | `db.add(student)`                                          | Add object to session          |
| Save changes   | `db.commit()`                                              | Commit transaction to database |
| Refresh object | `db.refresh(student)`                                      | Reload latest database values  |
| Get existing   | `student = db.get(Student, 1)`                             | Find student by ID             |
| Update         | `student.age = 25`                                         | Change student age             |
| Save update    | `db.commit()`                                              | Save updated value             |
| Delete         | `db.delete(student)`                                       | Mark object for deletion       |
| Save deletion  | `db.commit()`                                              | Commit deletion                |

# **Table 5: Most important methods to remember**

| Method           | Simple meaning                                         |
| ---------------- | ------------------------------------------------------ |
| `select()`       | Prepare SELECT query                                   |
| `where()`        | Apply filtering condition                              |
| `db.execute()`   | Execute SQL statement and return result rows           |
| `db.scalars()`   | Execute statement and return scalar values/ORM objects |
| `.all()`         | Get all results                                        |
| `.first()`       | Get first result                                       |
| `.one()`         | Expect exactly one result                              |
| `.one_or_none()` | Expect one result or None                              |
| `db.get()`       | Get record using primary key                           |
| `db.add()`       | Add new object to session                              |
| `db.add_all()`   | Add multiple objects                                   |
| `db.commit()`    | Save transaction                                       |
| `db.rollback()`  | Undo uncommitted transaction                           |
| `db.refresh()`   | Reload object from database                            |
| `db.delete()`    | Mark object for deletion                               |
| `func.count()`   | Count records                                          |
| `order_by()`     | Sort records                                           |
| `limit()`        | Restrict number of records                             |
| `offset()`       | Skip records                                           |

## **Important difference:&#x20;**`execute()`**&#x20;vs&#x20;**`scalars()`

```python
# Using execute()
result = db.execute(select(Student))
students = result.scalars().all()

# Using scalars() directly
students = db.scalars(select(Student)).all()
```

Both can retrieve Student ORM objects.

- `execute()` returns a Result containing rows.
- `scalars()` extracts the first selected value from each row.
- `db.scalars()` is convenient when you directly want ORM objects.

## **My recommendation for your FastAPI interviews**

Prioritize these 12 SQLAlchemy 2.0 concepts:

1. `select()`
2. `where()`
3. `db.execute()`
4. `db.scalars()`
5. `.all()` and `.first()`
6. `db.get()`
7. `and_()` and `or_()`
8. `ilike()`
9. `order_by()`
10. `limit()` and `offset()`
11. `func.count()`
12. `add()`, `commit()`, `refresh()`, `delete()`, `rollback()`

**One important rule:** SQLAlchemy 2.0 uses `select()` + `where()` as its standard query style. You will see this frequently in modern FastAPI applications.

Next, we can practice these with actual FastAPI interview tasks: filtering, searching, sorting, pagination, updating and deleting students.


`select` is not defined because installing SQLAlchemy does not automatically import its functions into your Python file.

You need to import it explicitly.

### **1. Add these imports in your Python file**

```python
from sqlalchemy import select, func, or_, and_, exists
from sqlalchemy.orm import Session
```

Now you can use:

```python
students = db.scalars(
    select(Student).where(Student.course == "Python")
).all()
```

### **2. Correct your requirements.txt**

You have both `sqlalchemy` and `SQLAlchemy>=2.0,<2.1`. They refer to the same package, so keep only one.

```txt
uvicorn[standard]
fastapi
SQLAlchemy>=2.0,<2.1
psycopg2-binary
pydantic
python-dotenv
```

### **3. Reinstall dependencies**

Activate your virtual environment and run:

```bash
pip install -r requirements.txt
```

Check the installed version:

```bash
pip show sqlalchemy
```

### **4. Important difference**

| Item                            | Purpose                     |
| ------------------------------- | --------------------------- |
| `requirements.txt`              | Installs Python packages    |
| `pip install sqlalchemy`        | Installs SQLAlchemy         |
| `from sqlalchemy import select` | Imports the select function |
| `select(Student)`               | Creates a SELECT query      |

**Remember:** Installing a package and importing its functions are two different things. Your SQLAlchemy 2.0 installation should work with `select()` after adding the import.