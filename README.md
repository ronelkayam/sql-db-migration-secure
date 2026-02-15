🛡️ Project Phoenix: Step 2 - Environment & Security
"Code is public, Secrets are private."
📌 Overview
In Phase 2 of the DevOps journey, we evolve our Migration Engine. The goal here is Decoupling Configuration from Code. We are moving away from hardcoded credentials (which is a major security risk) and adopting Environment Variables.

This approach ensures that our code remains generic and secure, allowing different developers to run it on different machines without modifying the source code.

🛠️ Tech Stack
Language: Python 3.x

Database: Microsoft SQL Server

Library: pyodbc, python-dotenv 🆕

Security: .gitignore protection for secrets.

📁 Project Structure
db_scripts/: Versioned SQL migration files.

src/migrate.py: The engine (now reads from environment).

.env: (New) Local file containing your DB secrets. Never commit this file!

.gitignore: Updated to ensure .env stays on your local machine.

🚀 Getting Started
1. Installation
Install the new dependency for environment management:

pip install python-dotenv

2.The .env File
Create a file named .env in the root directory of the project. This file is your local configuration.

DB_SERVER=YourServerAddress
DB_NAME=PhoenixDB
DB_USER=sa
DB_PASSWORD=YourStrongPassword

3.Running Migrations
The execution command remains the same, but the magic happens behind the scenes—Python will now automatically "inject" the variables from your .env file into the script:

python src/migrate.py
🔒 DevOps Best Practices Applied
Secret Management: We no longer push passwords to GitHub. If someone clones this repo, they won't see your credentials.

Portability: The same migrate.py script can now run on your laptop, your teammate's PC, or a production server by simply changing the .env file.

The .gitignore Rule: In this phase, we learn that the most important file in a DevOps project is often the one that isn't there (the excluded .env).