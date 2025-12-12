# SecureStrokeCare – Submission Checklist

This checklist summarises the features, security controls, testing steps, and documentation 
requirements for the SecureStrokeCare project. It is intended for verification before final submission.

## Functional Requirements

- [1] User registration works correctly  
- [2] Login and logout operations function as expected  
- [3] Passwords are encrypted using bcrypt  
- [4] Logged-in users can view the patient list  
- [5] Users can access patient detail pages  
- [6] Administrators can edit patient information  
- [7] Administrators can delete patient records  
- [8] Admin Dashboard is accessible only to admin users  
- [9] Security logs are visible to administrators  

## Security Requirements

- [1] Passwords are hashed (no plaintext stored anywhere)  
- [2] All SQLite queries use parameterised statements  
- [3] RBAC is correctly enforced through decorators  
- [4] Sensitive routes (admin pages) are protected  
- [5] Audit logs capture login attempts, record access, and modifications  
- [6] `.env` file contains all secrets and is excluded from Git  
- [7] No hard-coded secrets appear in the codebase  

## Code & Architecture Quality

- [1] Blueprint structure is clean and consistent  
- [2] SQLite handles user accounts separately from clinical data  
- [3] MongoDB stores all patient information and logs  
- [4] Security logging is centralised in one module  
- [5] Templates extend `base.html` for consistent UI  
- [6] UI styling follows the Elegant Blue design  

## Testing

- [1] `pytest` is installed and configured  
- [2] `test_auth.py` passes  
- [3] `test_admin.py` passes  
- [4] `test_stroke.py` passes  
- [5] Application runs without errors in test mode  

## Documentation

- [1] README.md explains:  
  - Purpose and scope of application  
  - Features and user roles  
  - Architecture overview  
  - Security mechanisms  
  - Setup instructions  
  - Testing instructions  
- [2] Project structure included in README  
- [3] Checklist included in submission  

## Git & Submission

- [1] All files added and committed (except `.env`)  
- [2] Final commit message is clear (e.g., “Final submission for COM7033”)  
- [3] GitHub repository is accessible  
- [4] Repository contains:  
  - Source code  
  - Templates  
  - Static files  
  - Tests  
  - README.md  
  - CHECKLIST.md  

