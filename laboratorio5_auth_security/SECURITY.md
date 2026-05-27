# SECURITY REPORT

## Q0
Why should cyber incident systems require authentication?

Authentication protects sensitive incident data and prevents unauthorized users from accessing, modifying, or deleting cybersecurity reports.


## Q1
Difference between authentication and authorization.

Authentication verifies the identity of a user.

Authorization determines what actions a user is allowed to perform after authentication.


## Q2
What happens if @login_required is removed?

Any user, including anonymous visitors, would be able to access protected views and sensitive incident information.


## Q3
Why are security headers important?

Security headers help protect web applications against attacks such as XSS, clickjacking, MIME sniffing, and session hijacking.


## Q4
Why should passwords never be stored in plain text?

Plain text passwords can be easily stolen and exposed. Password hashing protects user credentials even if the database is compromised.


## Q5
What is the purpose of django-axes?

django-axes protects applications against brute-force login attacks by limiting failed authentication attempts.


## Q6
How does role-based access control improve security?

Role-based access control restricts sensitive actions to authorized users only, reducing the risk of unauthorized modifications and privilege abuse.
