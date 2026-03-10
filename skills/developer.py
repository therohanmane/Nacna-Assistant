import os
import subprocess

class Developer:
    @staticmethod
    def get_git_status(repo_path="."):
        if not os.path.exists(os.path.join(repo_path, ".git")):
            return "This directory is not a git repository."
        
        try:
            result = subprocess.run(['git', '-C', repo_path, 'status', '-s'], capture_output=True, text=True)
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                if not lines or lines[0] == "":
                    return "The repository is clean."
                return f"There are {len(lines)} uncommitted changes in the repository."
            else:
                return "Failed to get git status."
        except FileNotFoundError:
            return "Git is not installed."
        except Exception as e:
            return f"Error checking git: {str(e)}"

    @staticmethod
    def run_tests(command="pytest"):
        try:
            # Run without blocking indefinitely
            result = subprocess.Popen(command.split(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f"Started running tests with command {command}."
        except FileNotFoundError:
            return f"The test command {command} was not found."
        except Exception as e:
            return f"Error running tests: {str(e)}"
