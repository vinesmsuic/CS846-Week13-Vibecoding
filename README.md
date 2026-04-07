# CS846-Week13-Vibecoding

## Overview
This is a minimal microblogging application built using Flask. The app supports user authentication, posting, liking, replying, and exporting logs in Markdown format. It is designed to be simple, functional, and easy to set up.

## Features
- User authentication (login/logout)
- Create, like, and reply to posts
- Export logs in Markdown format
- Modern and responsive UI
- Fully tested with `pytest`

## Requirements
- Python 3.8+
- Flask
- SQLAlchemy
- pytest
- `uv` for environment management

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd CS846-Week13-Vibecoding
```

### 2. Set Up the Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
uv run python run.py
```

The app will be available at `http://127.0.0.1:5000`.

### 5. Run Tests
```bash
pytest
```

## File Structure
```
CS846-Week13-Vibecoding/
├── app/                # Application code (routes, models, templates)
├── tests/              # Test cases
├── run.py              # Entry point for the app
├── requirements.txt    # Python dependencies
├── uv-manage.md        # Environment management instructions
├── .gitignore          # Git ignore file
└── README.md           # Project documentation
```

## Contributing
Feel free to fork this repository and submit pull requests. For major changes, please open an issue first to discuss what you would like to change.

## License
This project is licensed under the MIT License. See the LICENSE file for details.
