PSD PROJECT – API LIST AND DESCRIPTION

1. HEALTH AND USER MANAGEMENT

GET /api/health
- Check application health.

GET /api/me
- Get authenticated user details and role.

GET /api/demo-users
- Get demo users for local testing.


2. SPACE MANAGEMENT

POST /api/spaces
- Create a new workspace.

GET /api/spaces
- List accessible workspaces.

GET /api/spaces/{space_id}/state
- Get workflow status, progress, permissions and tasks.


3. EVIDENCE AND FILE MANAGEMENT

POST /api/spaces/{space_id}/uploads
- Generate an S3 presigned URL for document upload.

GET /api/spaces/{space_id}/files
- List uploaded documents.

GET /api/spaces/{space_id}/files/{file_id}
- Get specific document details.

GET /api/spaces/{space_id}/files/{file_id}/parsed
- Get extracted document content.

GET /api/samples
- List available sample documents and texts.

POST /api/spaces/{space_id}/files/samples/{sample_id}
- Add a sample document to a workspace.


4. HUMAN WORKFLOW AND APPROVAL

PUT /api/spaces/{space_id}/steps/{key}/text
- Save human-entered text.

POST /api/spaces/{space_id}/steps/{key}/release
- Complete a step and unlock the next step.

POST /api/spaces/{space_id}/steps/{key}/recheck
- Request another review when earlier input changes.

POST /api/spaces/{space_id}/steps/{key}/decision
- Approve, request changes or select a branch.

GET /api/spaces/{space_id}/decisions
- Retrieve decision and approval history.


5. AI AGENT MANAGEMENT

POST /api/spaces/{space_id}/steps/{key}/preflight
- Validate required inputs before executing an agent.

POST /api/spaces/{space_id}/steps/{key}/sessions
- Create a new AI agent conversation session.

GET /api/spaces/{space_id}/steps/{key}/sessions
- List the user's agent sessions.

GET /api/spaces/{space_id}/sessions/{session_id}
- Get session details and conversation history.

POST /api/spaces/{space_id}/sessions/{session_id}/turns
- Send a message to an AI agent and stream its response.

GET /api/spaces/{space_id}/jobs/{job_id}/progress?agent=
- Check AI agent execution progress.

POST /api/spaces/{space_id}/jobs/{job_id}/stop?agent=
- Request to stop a running AI agent.

GET /api/spaces/{space_id}/steps/{key}/runs
- Retrieve agent execution history.

GET /api/spaces/{space_id}/drafts/{revision_id}
- Retrieve AI-generated drafts and review results.


6. REFERENCE LIBRARY

GET /api/reference
- List available reference documents and versions.

POST /api/reference/{slot}/uploads
- Generate an upload URL for reference documents.

GET /api/reference/{slot}/{version}/parsed
- Retrieve extracted reference document content.


SUMMARY

Health and User Management: 3 APIs
Space Management: 3 APIs
Evidence and File Management: 6 APIs
Human Workflow and Approval: 5 APIs
AI Agent Management: 9 APIs
Reference Library: 3 APIs

Total Planned APIs: 29

Standard APIs: 28
Streaming API: 1
