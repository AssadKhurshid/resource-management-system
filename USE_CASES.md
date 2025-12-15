# Use Cases - Resource Management System

## Use Case 1: Student Registration and Interest Profile Setup

**Actor**: New Student

**Precondition**: Student has not registered yet

**Main Flow**:
1. Student navigates to the registration page
2. Student enters email address, first name, last name, and password
3. Student selects areas of interest from the available list:
   - AI (Artificial Intelligence)
   - Software Development
   - Semantic Ontology
   - Business
   - Data Science
   - Research
   - Innovation
   - Cybersecurity
4. Student submits the registration form
5. System validates that email is unique
6. System hashes the password securely
7. System creates student profile with selected interests
8. System automatically logs in the student
9. System redirects to personalized dashboard

**Alternative Flow 1: Duplicate Email**
- At step 5, if email already exists
- System displays error: "Email already registered"
- Student can try different email or login instead

**Alternative Flow 2: Missing Required Fields**
- At step 4, if email or password is missing
- System displays error: "Email and password required"
- Student completes required fields

**Postcondition**: 
- Student account created in database
- Student is logged in
- Student interests are associated with their profile

**Business Value**: 
Enables personalized recommendations from the start, improving student engagement with institute resources.

---

## Use Case 2: Personalized Resource Discovery

**Actor**: Registered Student

**Precondition**: 
- Student is logged in
- Student has selected at least one interest

**Main Flow**:
1. Student clicks "Get Recommendations" on dashboard
2. System retrieves student's interest profile
3. System queries database for events matching student interests
4. System queries database for documents matching student interests
5. System queries database for projects matching student interests
6. System ranks results by relevance (number of matching interests)
7. System displays categorized recommendations:
   - Upcoming events with date, location, capacity
   - Relevant documents with type and description
   - Research projects with status and year
8. Student browses recommended resources
9. Student can view details of any resource

**Alternative Flow 1: No Interests Set**
- At step 2, if student has no interests
- System displays message: "Please set your interests to get recommendations"
- System suggests updating profile

**Alternative Flow 2: No Matching Resources**
- At steps 3-5, if no resources match student interests
- System displays: "No recommendations found for your interests"
- System suggests browsing all resources or updating interests

**Postcondition**: 
Student discovers relevant institute resources tailored to their academic interests.

**Business Value**: 
Increases resource utilization by connecting students with relevant opportunities, reducing information overload.

---

## Use Case 3: Search and Filter Institute Resources

**Actor**: Registered Student

**Precondition**: Student is logged in

**Main Flow**:
1. Student enters search query in search bar (e.g., "machine learning")
2. Student optionally selects resource type filter:
   - All (default)
   - Events only
   - Documents only
   - Projects only
   - Contacts only
3. Student clicks "Search" button
4. System performs full-text search across selected resource types
5. System searches in:
   - Event titles and descriptions
   - Document titles and descriptions
   - Project titles and descriptions
   - Contact names and departments
6. System returns all matching results grouped by type
7. System displays results with highlighting of matching terms
8. Student clicks on a result to view full details

**Alternative Flow 1: No Results Found**
- At step 6, if no resources match the query
- System displays: "No results found. Try different keywords."
- System suggests popular searches or browsing by category

**Alternative Flow 2: Empty Search Query**
- At step 1, if student submits empty search
- System displays error: "Please enter a search query"
- Student enters valid search term

**Postcondition**: 
Student finds specific resources they were looking for.

**Business Value**: 
Enables quick access to specific information, improving student productivity and resource accessibility.

---

## Use Case 4: Browse All Resources by Category

**Actor**: Registered Student

**Precondition**: Student is logged in

**Main Flow**:
1. Student selects a category from dashboard:
   - All Events
   - All Documents
   - All Projects
   - All Contacts
2. System retrieves all resources of selected type
3. System displays resources in organized list format
4. For Events: Shows title, date, location, description, capacity
5. For Documents: Shows title, type, description, file path
6. For Projects: Shows title, year, status, description
7. For Contacts: Shows name, role, department, email, phone, office
8. Student scrolls through list
9. Student can click on any resource for more details

**Alternative Flow: No Resources in Category**
- At step 2, if category is empty
- System displays: "No [category] available at this time"
- System suggests checking other categories

**Postcondition**: 
Student has overview of all available resources in chosen category.

**Business Value**: 
Provides comprehensive view of institute offerings, ensuring students don't miss opportunities.

---

## Use Case 5: Access Staff and Department Contacts

**Actor**: Registered Student

**Precondition**: Student is logged in

**Main Flow**:
1. Student navigates to Contacts section
2. System displays all staff contacts with:
   - Name
   - Role (e.g., Professor, Coordinator, Manager)
   - Department
   - Email address
   - Phone number
   - Office location
3. Student can search for specific staff member
4. Student finds relevant contact
5. Student uses provided email or phone to reach out

**Alternative Flow: Search for Specific Department**
- At step 3, student searches by department name
- System filters contacts by department
- Student finds all staff in that department

**Postcondition**: 
Student successfully identifies and contacts appropriate staff member.

**Business Value**: 
Simplifies communication between students and staff, reducing administrative overhead.

---

## Use Case 6: User Authentication and Session Management

**Actor**: Returning Student

**Precondition**: Student has previously registered

**Main Flow**:
1. Student navigates to login page
2. Student enters email and password
3. System verifies credentials:
   - Checks if email exists
   - Validates password hash
4. System creates secure session
5. System updates last login timestamp
6. System redirects to dashboard
7. Student uses system with authenticated session
8. When finished, student clicks "Logout"
9. System destroys session
10. System redirects to homepage

**Alternative Flow 1: Invalid Credentials**
- At step 3, if email doesn't exist or password is wrong
- System displays: "Invalid credentials"
- Student can retry or use password reset (future feature)

**Alternative Flow 2: Session Timeout**
- During step 7, if session expires
- System requires re-authentication
- Student logs in again

**Postcondition**: 
- On login: Student has active authenticated session
- On logout: Student session is terminated

**Business Value**: 
Ensures secure access to personalized features while maintaining data privacy.

---

## System Integration Points

### Database Integration
- All use cases interact with SQLite database
- Student, Interest, Event, Document, Project, Contact tables
- Many-to-many relationships for interests

### Authentication System
- Password hashing using Werkzeug (PBKDF2)
- Session-based authentication
- Login required for all resource access

### Recommendation Engine
- Content-based filtering using interest matching
- Future: Collaborative filtering based on student behavior
- Future: Hybrid approach with ML models

---

## Non-Functional Requirements Addressed

**Security**:
- Passwords are hashed, never stored in plain text
- Session-based authentication prevents unauthorized access
- SQL injection prevention via ORM

**Performance**:
- Database queries optimized with proper joins
- In-memory database for fast testing
- Lazy loading for relationships

**Usability**:
- Intuitive web interface
- Clear error messages
- Responsive feedback on actions

**Maintainability**:
- Clean, modular code structure
- Comprehensive unit tests (18 tests, 85%+ coverage)
- Well-documented API endpoints