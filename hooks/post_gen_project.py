import subprocess
import sys

def uv_setup():
    subprocess.run('uv venv',shell=True, check=True)
    subprocess.run('uv sync', check=True, shell=True)

def git_setup():
    print("🌱 Initializing Git repository...")
    subprocess.run('git init', shell=True, check=True)
    subprocess.run('git add .',  shell=True, check=True)
    subprocess.run('git commit -m "git setup complete 🎉"', shell=True, check=True)
    if "{{ cookiecutter.setup_development_branch }}" == "y":
        subprocess.run('git branch development',  shell=True, check=True)
        subprocess.run('git switch development', shell=True, check=True)
        print("You are currently in development branch")
    print("✅ Git initialized.")

if __name__ == "__main__":
    uv_setup()
    if "{{ cookiecutter.setup_git }}" == "y":
        git_setup()
    else:
        print("⏭️ Skipping Git initialization.")

