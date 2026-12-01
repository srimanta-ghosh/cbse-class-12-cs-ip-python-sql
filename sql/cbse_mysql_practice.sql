-- CBSE Class 12 CS (083) & IP (065) - MySQL practice queries
-- Run these in your browser: https://csip12.in/sql-lab

CREATE TABLE Department (
    DeptID   INT PRIMARY KEY,
    DeptName VARCHAR(30) NOT NULL,
    Location VARCHAR(30)
);

CREATE TABLE Employee (
    EmpID   INT PRIMARY KEY,
    EmpName VARCHAR(40) NOT NULL,
    Salary  INT,
    DeptID  INT,
    FOREIGN KEY (DeptID) REFERENCES Department(DeptID)
);

INSERT INTO Department VALUES
(10, 'IT', 'Bengaluru'),
(20, 'HR', 'Kolkata'),
(30, 'Sales', 'Delhi');

INSERT INTO Employee VALUES
(101, 'Rohan', 65000, 10),
(102, 'Ananya', 52000, 20),
(103, 'Vikram', 78000, 10),
(104, 'Sneha', 48000, 30),
(105, 'Arjun', 60000, 10);

-- 1. Department-wise employee count and average salary, only departments with at least 2 employees
SELECT DeptID, COUNT(*) AS EmpCount, AVG(Salary) AS AvgSalary
FROM Employee
GROUP BY DeptID
HAVING COUNT(*) >= 2;

-- 2. Employee name, salary and department name (equi-join), highest salary first
SELECT E.EmpName, E.Salary, D.DeptName
FROM Employee E, Department D
WHERE E.DeptID = D.DeptID
ORDER BY E.Salary DESC;

-- 3. WHERE filters rows before grouping, HAVING filters groups after GROUP BY
SELECT DeptID, MAX(Salary) AS Highest
FROM Employee
WHERE Salary > 50000
GROUP BY DeptID
HAVING MAX(Salary) > 60000;
