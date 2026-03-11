# Issue Drafts

These drafts are based on the feature gaps between the current Mergington activity signup app and the more complete club-management system we reviewed.

## 1. Add Persistent Data Models and Storage

**Suggested title**
Add persistent storage for activities, students, clubs, and registrations

**Suggested labels**
`backend`, `database`, `enhancement`

**Body**
Replace the current in-memory dictionaries with persistent storage so data survives server restarts and can support more advanced workflows.

Current limitations:
- Activities are stored in memory only.
- Student records are not managed as first-class entities.
- Registrations are simple email strings inside activity objects.

Scope:
- Add a database layer for activities, students, and registrations.
- Define models and CRUD operations.
- Update API endpoints to use persistent data.
- Preserve existing behavior for listing activities and signing up.

Acceptance criteria:
- Activities persist across restarts.
- Student signups and unregister actions persist across restarts.
- Existing `/activities`, signup, and unregister flows still work.
- Data model is documented in the repo.

## 2. Add Authentication and Role-Based Access

**Suggested title**
Implement authentication and role-based access for students and administrators

**Suggested labels**
`backend`, `auth`, `enhancement`

**Body**
Introduce user authentication and role-based permissions so the system can support both student-facing and admin-facing workflows.

Roles to support initially:
- Student
- Admin

Scope:
- Add login support.
- Add a user model with role information.
- Restrict admin-only operations behind authentication.
- Keep student activity browsing simple and accessible.

Acceptance criteria:
- Users can log in and maintain a session.
- Admin-only actions are protected.
- Student users can still browse activities and manage their own signups.
- Unauthorized access returns a clear error or redirect.

## 3. Introduce Clubs and Club Management

**Suggested title**
Add clubs as first-class entities with admin CRUD management

**Suggested labels**
`backend`, `frontend`, `enhancement`

**Body**
Extend the system from a flat list of activities into a club-based model where activities can belong to clubs or organizations.

Scope:
- Add a club model.
- Support club fields such as name, description, category, and status.
- Provide admin CRUD for clubs.
- Link activities to clubs.

Acceptance criteria:
- Clubs can be created, edited, listed, and archived or deactivated.
- Activities can optionally belong to a club.
- The UI can show which club owns an activity.
- Club data is persisted.

## 4. Add Club Membership and Committee Roles

**Suggested title**
Support club membership management and committee roles

**Suggested labels**
`backend`, `frontend`, `enhancement`

**Body**
Add the ability to manage club rosters and assign roles such as president, secretary, treasurer, or member.

Scope:
- Add club membership records.
- Add committee role support.
- Provide admin or club-lead flows to add, remove, and update members.
- Display membership rosters in the UI.

Acceptance criteria:
- A club can have members beyond activity participants.
- Members can be assigned roles.
- Membership changes are persisted.
- Role changes are reflected in the UI and API.

## 5. Add Admin Dashboard and Operational Metrics

**Suggested title**
Create an administrator dashboard for clubs, activities, and registrations

**Suggested labels**
`frontend`, `backend`, `enhancement`

**Body**
Provide a central dashboard for administrators to monitor the system instead of relying only on raw API data.

Suggested metrics:
- Total clubs
- Total activities
- Total registrations
- Open capacity by activity
- Most popular activities

Scope:
- Add an admin dashboard page.
- Aggregate key metrics in the backend.
- Display recent operational data in a readable layout.

Acceptance criteria:
- Admins can view summary metrics in one place.
- Dashboard values are driven by persisted system data.
- Popular or full activities are easy to identify.

## 6. Add Notifications and Account Security Flows

**Suggested title**
Add user notifications and basic account security workflows

**Suggested labels**
`backend`, `auth`, `enhancement`

**Body**
Improve usability and administration by introducing notification support and stronger account lifecycle controls.

Scope:
- Add in-app notifications for signup and admin actions.
- Add password reset or first-login password change support.
- Add account-state handling for inactive or temporary users.

Acceptance criteria:
- Users receive visible feedback for important actions beyond transient UI messages.
- The system supports at least one secure password reset or first-login update flow.
- Account states are enforced consistently.

## 7. Add a Master Calendar for School and Club Events

**Suggested title**
Build a master calendar for school-wide and club-owned events

**Suggested labels**
`frontend`, `backend`, `enhancement`

**Body**
Add a centralized calendar so activities and school events can be viewed in a time-based format instead of only as a list.

Scope:
- Add a calendar event model.
- Support event title, date, optional end date, category, and description.
- Provide admin CRUD for calendar events.
- Add a calendar UI view.

Acceptance criteria:
- Events can be created, edited, listed, and deleted.
- Users can view events in a calendar-oriented interface.
- Activity schedules and school events can coexist in the same system.

## 8. Add Audit Logging for Admin Actions

**Suggested title**
Track audit logs for administrative and membership changes

**Suggested labels**
`backend`, `observability`, `enhancement`

**Body**
Introduce audit logging so important administrative actions are traceable.

Suggested actions to log:
- Create or update club
- Change club status
- Add or remove member
- Change committee role
- Create or update calendar event

Acceptance criteria:
- Important admin actions generate audit records.
- Logs include actor, action type, timestamp, and target entity.
- Audit records can be reviewed from the admin side or queried via API.

## 9. Add Club Profile Pages

**Suggested title**
Add club profile pages with leadership, mission, and activity information

**Suggested labels**
`frontend`, `backend`, `enhancement`

**Body**
Provide a richer club presentation layer so each organization can have a profile page instead of only existing as metadata behind activities.

Scope:
- Add club profile fields such as mission, vision, description, and leadership.
- Add a public or internal-facing profile page.
- Show related activities and membership summary.

Acceptance criteria:
- Each club has a profile page.
- Club profile data can be edited by authorized users.
- Related activities are visible from the profile page.

## 10. Add Event Approval Workflow for Admin-Reviewed Activities

**Suggested title**
Implement an event proposal and approval workflow

**Suggested labels**
`backend`, `workflow`, `enhancement`

**Body**
Support a more structured event-management process where clubs or users can propose events and admins can approve or reject them.

Scope:
- Add an event proposal model with status tracking.
- Allow authorized users to submit proposals.
- Allow admins to review, approve, or reject proposals.
- Surface proposal status in the UI.

Acceptance criteria:
- Proposed events can move through a tracked workflow.
- Admin decisions are recorded.
- Approved proposals can be promoted into scheduled events.
- Users can see the current status of submitted proposals.