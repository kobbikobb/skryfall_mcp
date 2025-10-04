# 1. Create and activate virtual environment

python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies

pip install -r requirements.txt

# 3. Run the app

python main.py

# 4. Run tests

pytest -v
