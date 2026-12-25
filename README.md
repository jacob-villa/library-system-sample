# Library management system

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

    python -m library.cli add "Dune" "Frank Herbert"
    python -m library.cli list
    python -m library.cli borrow 1 Aki
    python -m library.cli return 1

Checks (same as CI):

    python -m pytest -v
    python -m mypy --strict library tests
    python -m bandit -r library
    python -m pip_audit -r requirements.txt
