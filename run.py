#!/usr/bin/env python3
"""
Run helper for Streamlit app.
Usage:
  python run.py           # runs streamlit_app.py or app.py
  python run.py --file app.py
  python run.py --install  # installs requirements then runs
"""
import os
import sys
import subprocess
import argparse


def install_requirements(reqfile="requirements.txt"):
    if not os.path.exists(reqfile):
        print(f"Requirements file not found: {reqfile}")
        return False
    cmd = [sys.executable, "-m", "pip", "install", "-r", reqfile]
    return subprocess.call(cmd) == 0


def find_entry():
    for name in ("streamlit_app.py", "app.py"):
        if os.path.exists(name):
            return name
    return None


def run_streamlit(entry):
    cmd = [sys.executable, "-m", "streamlit", "run", entry]
    return subprocess.call(cmd)


def main():
    parser = argparse.ArgumentParser(description="Run Streamlit app helper")
    parser.add_argument("--file", "-f", help="Streamlit entry file (default: streamlit_app.py or app.py)")
    parser.add_argument("--install", action="store_true", help="Install requirements before running")
    args = parser.parse_args()

    entry = args.file or find_entry()
    if not entry:
        print("No entry file found (streamlit_app.py or app.py).")
        sys.exit(2)

    if args.install:
        print("Installing requirements...")
        ok = install_requirements()
        if not ok:
            print("Failed to install requirements. Aborting.")
            sys.exit(1)

    print(f"Launching Streamlit with: {entry}")
    rc = run_streamlit(entry)
    sys.exit(rc)


if __name__ == "__main__":
    main()
