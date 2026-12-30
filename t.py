API	                 Description
GET /api/health	         Check application health.
GET /api/me	         Get logged-in user details.
GET /api/demo-users	 Get demo users for local testing.
POST /api/spaces	  Create a workspace.
GET /api/spaces	           List accessible workspaces.
GET /api/spaces/{s}/state	Get current workflow progress.
API	Description
POST /api/spaces/{s}/uploads	Generate a document upload URL.
GET /api/spaces/{s}/files	List uploaded documents.
GET /api/spaces/{s}/files/{file_id}	Get document details.
GET /api/spaces/{s}/files/{file_id}/parsed	Get extracted document content.
GET /api/samples	List sample documents and texts.
POST /api/spaces/{s}/files/samples/{sample_id}	Add a sample document.
