# **FastAPI Student Management Project – From Scratch to CRUD**

Follow these steps in the same order whenever you get a FastAPI + PostgreSQL project task in an interview.

## **Step 1: Create project and install packages**

   type deactivate to comes out of venv of other project.

1. Create project folder `student_management`.
2. Create virtual environment: `python -m venv .venv`
3. Activate virtual environment.
4. Install FastAPI: `pip install fastapi`
5. Install server: `pip install uvicorn`
6. Install ORM: `pip install sqlalchemy`
7. Install PostgreSQL driver: `pip install psycopg2-binary`
8. Install validation library: `pip install pydantic`

## **Step 2: Create PostgreSQL database and table**

1. Open pgAdmin.
2. Create database `student_db`.
3. Open Query Tool.
4. Create table `students`.
5. Define columns: `id`, `name`, `age`, `course`.
6. Set `id` as Primary Key and Auto Increment.
7. Execute SQL query.
8. Verify table inside pgAdmin.

Example SQL:

```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INTEGER NOT NULL,
    course VARCHAR(100) NOT NULL
);
```

## **Step 3: Create project file structure**

```plaintext
student_management/
│
├── database.py
├── models.py
├── schemas.py
├── main.py
└── .env
```

## **Step 4: Database connection – database.py**

1. Import `create_engine` from SQLAlchemy.
2. Import `sessionmaker` from SQLAlchemy.
3. Import `declarative_base` from SQLAlchemy.
4. Define PostgreSQL database URL.
5. Create `engine = create_engine(DATABASE_URL)`.
6. Create `SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)`.
7. Create `Base = declarative_base()`.
8. Create database session dependency using `get_db()`.
9. Inside `get_db()`, create `db = SessionLocal()`.
10. Use `yield db` to provide session to API.
11. Close session using `db.close()` inside `finally`.

## **Step 5: Create SQLAlchemy model – models.py**

1. Import `Column` and required SQLAlchemy data types.
2. Import `Base` from `database.py`.
3. Create class `Student(Base)`.
4. Set `__tablename__ = "students"`.
5. Define `id = Column(Integer, primary_key=True, index=True)`.
6. Define `name = Column(String, nullable=False)`.
7. Define `age = Column(Integer, nullable=False)`.
8. Define `course = Column(String, nullable=False)`.

## **Step 6: Create Pydantic schemas – schemas.py**

1. Import `BaseModel`.
2. Create `StudentCreate` schema for POST request.
3. Add `name`, `age`, `course` fields.
4. Create `StudentResponse` schema for API response.
5. Add `id`, `name`, `age`, `course` fields.
6. Set `model_config = ConfigDict(from_attributes=True)` in response schema.

## **Step 7: Create FastAPI application – main.py**

1. Import `FastAPI`.
2. Import `Depends` from FastAPI.
3. Import `Session` from SQLAlchemy.
4. Import `get_db` from `database.py`.
5. Import `Student` from `models.py`.
6. Import schemas from `schemas.py`.
7. Create `app = FastAPI()`.
8. Create database tables using `Base.metadata.create_all(bind=engine)` if you are using SQLAlchemy to create tables instead of manually creating them in pgAdmin.

## **Step 8: Create CRUD API endpoints**

### **1. POST – Create student**

1. Create `@app.post("/students")`.
2. Receive data using `student: StudentCreate`.
3. Accept database session using `db: Session = Depends(get_db)`.
4. Create object: `new_student = Student(**student.model_dump())`.
5. Add object: `db.add(new_student)`.
6. Save changes: `db.commit()`.
7. Refresh object: `db.refresh(new_student)`.
8. Return `new_student`.

### **2. GET – Read all students**

1. Create `@app.get("/students")`.
2. Accept database session using `Depends(get_db)`.
3. Fetch records: `students = db.query(Student).all()`.
4. Return `students`.

### **3. GET – Read student by ID**

1. Create `@app.get("/students/{student_id}")`.
2. Accept `student_id` as path parameter.
3. Fetch student using `db.query(Student).filter(Student.id == student_id).first()`.
4. Check if student exists.
5. If not found, raise `HTTPException(status_code=404)`.
6. Return student.

### **4. PUT – Update complete student**

1. Create `@app.put("/students/{student_id}")`.
2. Receive `student_id` and `StudentCreate` data.
3. Get existing student from database.
4. Check if student exists.
5. Update fields using `student.name`, `student.age`, `student.course`.
6. Commit changes using `db.commit()`.
7. Refresh using `db.refresh()`.
8. Return updated student.

### **5. PATCH – Update partial student**

1. Create `@app.patch("/students/{student_id}")`.
2. Receive data using `student: StudentUpdate`.
3. Get existing student from database.
4. Check if student exists.
5. Get updated fields using `student.model_dump(exclude_unset=True)`.
6. Loop through fields using `for key, value in update_data.items()`.
7. Update using `setattr(existing_student, key, value)`.
8. Commit changes.
9. Refresh student.
10. Return updated student.

### **6. DELETE – Delete student**

1. Create `@app.delete("/students/{student_id}")`.
2. Receive `student_id`.
3. Get student from database.
4. Check if student exists.
5. Delete using `db.delete(student)`.
6. Commit changes using `db.commit()`.
7. Return success message.

## **Step 9: Run FastAPI server**

1. Open terminal in project folder.
2. Run `uvicorn main:app --reload`.
3. Open `http://127.0.0.1:8000`.
4. Open `http://127.0.0.1:8000/docs`.
5. Test POST, GET, PUT, PATCH and DELETE.

## **Step 10: Verify CRUD operations**

| Operation      | API    | Expected result         |
| -------------- | ------ | ----------------------- |
| Create         | POST   | New student added       |
| Read all       | GET    | All students displayed  |
| Read one       | GET    | Student by ID           |
| Update         | PUT    | All fields updated      |
| Partial update | PATCH  | Selected fields updated |
| Delete         | DELETE | Student deleted         |

## **Important: Remember this complete development flow**

1. **Create project and install packages**
2. **Create PostgreSQL database and table**
3. **Configure database connection** (`engine`, `SessionLocal`, `Base`, `get_db`)
4. **Create SQLAlchemy model** (`Student`)
5. **Create Pydantic schemas** (`StudentCreate`, `StudentResponse`, `StudentUpdate`)
6. **Create FastAPI application** (`app = FastAPI()`)
7. **Create CRUD endpoints** (POST, GET, PUT, PATCH, DELETE)
8. **Run server** (`uvicorn main:app --reload`)
9. **Test APIs** (Swagger `/docs`)

**One important interview point:** You can create PostgreSQL tables in two ways:

- **Approach 1:** Manually create tables using pgAdmin SQL Query Tool.
- **Approach 2:** Create SQLAlchemy models and use `Base.metadata.create_all(bind=engine)` to create tables automatically.

If you create the table manually, make sure the SQLAlchemy model matches the table structure.

**My suggestion:** Practise this complete flow from memory without looking at notes. Once you can build this Student Management CRUD project independently, you will have a strong foundation for practical FastAPI interviews.