# Login Validation System

A Python authentication script that applies real security concepts
like brute force protection, input validation, and audit logging.

## Features
- 3 login attempt limit (brute force protection)
- Password length validation (6-12 characters)
- Hidden password input using getpass
- Failed attempts logged automatically to auth_log.txt with timestamp

## How to Run
1. Clone the repo
2. Run `python login.py` in your terminal
3. To see logging in action, fail 3 attempts and check auth_log.txt

## What I Learned
- Python while loops and input validation
- Security-conscious design with getpass
- Audit logging using Python's built in logging module
