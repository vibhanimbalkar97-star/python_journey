Yes! I recommend that we now switch from **learning concepts individually to practical interview-style coding practice**.

Tumne FastAPI ke important concepts cover kar liye hain. Ab goal hai ki interviewer agar requirement de, toh tum khud decide kar sako:

- Kaunsa API banana hai?
- Kaunsa SQLAlchemy method use karna hai?
- Query kaise likhni hai?
- Filtering, sorting, pagination kaise combine karni hai?
- JOIN kab use karna hai?
- Errors kaise debug karne hain?

Hum ek hi practical project use karenge: **Student Management System**.

# **1. Our interview practice project**

Existing Student Management project ko extend karenge.

**Student Management System**

**Students table**

| id | name  | age | course_id |
| -- | ----- | --- | --------- |
| 1  | Rahul | 22  | 101       |
| 2  | Priya | 24  | 102       |
| 3  | Amit  | 21  | 101       |

Many students belong to one course

**Courses table**

| id  | course_name |
| --- | ----------- |
| 101 | Python      |
| 102 | React       |

Is project mein hum CRUD, filters, search, sorting, pagination, relationships aur JOINs sab practice karenge.

# **2. Complete interview practice roadmap**

Main practice ko 5 rounds mein divide karunga.

**Round 1 – CRUD APIs**

Foundation

- Create Student API
- Get all students
- Get student by ID
- Update student using PUT
- Partial update using PATCH
- Delete student

  **Round 2 – Filtering, Search, Sorting**
- Filter students by age
- Filter by course
- Search by student name
- Search using partial name
- Sort by name or age
- Combine multiple filters

  **Round 3 – Pagination**
- Implement limit and offset
- Page number and page size
- Combine pagination with filtering
- Combine pagination with sorting
- Return total count and page information

  **Round 4 – Relationships and JOINs**
- Create Course model
- One-to-Many relationship
- `relationship()` and `back_populates`
- INNER JOIN
- LEFT JOIN
- Filter using joined tables
- Nested Pydantic response
- Eager loading

  **Round 5 – Real interview scenarios**
- Find students older than a given age
- Find students enrolled in Python
- Find courses having more than 5 students
- Find students without a course
- Combine JOIN + filter + sort + pagination
- Debug incorrect SQLAlchemy queries

# **3. How will we practice each question?**

This is the most important part.

I will behave like an interviewer.

For example:

Interview question 1

**Requirement:**

Create an API to get all students whose age is greater than 20.

Expected endpoint:

```http
GET /students/filter?age=20
```

**Your task:**

1. Decide which HTTP method to use.
2. Write the FastAPI endpoint.
3. Write the SQLAlchemy query.
4. Test in Swagger `/docs`.
5. Explain how the query works.
6. Show the expected response.
7. Debug if the result is incorrect.

   **Interviewer follow-up questions:**

- What if age is missing?
- What if age is a string?
- What if no students match?
- How will you add course filtering?
- How will you add pagination?

**Important:** Main initially complete solution nahi dunga. Pehle tum attempt karogi. Uske baad main code review karunga, mistakes explain karunga, aur production-level approach dikhaunga.

# **4. What you should explain while coding**

Har question mein hum ye checklist follow karenge:

| Step | What you should understand                 |
| ---- | ------------------------------------------ |
| 1    | Requirement kya hai?                       |
| 2    | Endpoint ka URL kya hoga?                  |
| 3    | GET, POST, PUT, PATCH or DELETE?           |
| 4    | Request parameters kya hain?               |
| 5    | SQLAlchemy query kaise banegi?             |
| 6    | Database se kya return hoga?               |
| 7    | Pydantic response schema kya hoga?         |
| 8    | Expected output kya hoga?                  |
| 9    | Error aaye toh debug kaise karenge?        |
| 10   | Interviewer ko code explain kaise karenge? |

# **5. Let's start – Round 1, Question 1**

Practical interview begins

**Interviewer:**

You have a Student Management application using FastAPI and PostgreSQL.

Create an API to add a new student into the database.

Student table fields:

| Field  | Type                 |
| ------ | -------------------- |
| id     | Integer, Primary Key |
| name   | String               |
| age    | Integer              |
| course | String               |

Expected API:

```http
POST /students
```

Expected request body:

```json
{
    "name": "Rahul",
    "age": 22,
    "course": "Python"
}
```

Expected response:

```json
{
    "id": 1,
    "name": "Rahul",
    "age": 22,
    "course": "Python"
}
```

### **Your first task**

Tell me how you would implement this API.

You can write the code for:

1. Pydantic request schema.
2. FastAPI POST endpoint.
3. SQLAlchemy database insert.

**Write your code or explain your approach:**

Submit my answer

We'll proceed one question at a time, from beginner-level coding to actual interview scenarios.