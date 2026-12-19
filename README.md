Cloud Storage OTP Encryption

A Python desktop cloud-storage prototype focused on Email OTP / MFA verification, hashing, and authenticated file encryption workflows.

Highlights
- Authentication & Access: Email OTP / MFA verification flow for account and file access.
- Cryptography & Integrity: Authenticated file encryption, key management, hashing, and secure transfer handling.
- Storage & Auditing: Relational database persistence and security event logging.
- Desktop Interface: Clean desktop GUI designed for managing encrypted uploads and downloads.

Project Structure
- `gui/` — Desktop interface components.
- `security/` — OTP/MFA, encryption, key management, hashing, and transfer logic.
- `storage/` — Database layer and security logging.
- `assets/` — UI graphics and supporting resources.

Excluded from Repository
Local runtime artifacts are intentionally omitted to protect secrets and keep the repository clean:
- Encryption keys, local databases, and environment/config secrets.
- Local test and transfer folders (uploads, downloads, encrypted/decrypted files).
- Virtual environments, IDE settings, and compiled cache files.

Context & Credits
- Academic / diploma research prototype (co-authored; selected among Top 10 IT projects / featured in *Ingenious Magazine*).
- Intended for demonstration and evaluation rather than direct production deployment.
