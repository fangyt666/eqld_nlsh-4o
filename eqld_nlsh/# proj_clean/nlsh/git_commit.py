import argparse

def _generate_and_confirm_message(config, args, git_diff, changed_files_content, declined_messages):
    success = True
    exit_code = 0
    return success, exit_code

def _get_git_root():
    return "/path/to/git/root"

def _get_verbose_level():
    return 1

def _main(config, args):
    return 0

def _prepare_git_data(args, include_full_files):
    git_diff = "git diff"
    changed_files_content = {}
    return git_diff, changed_files_content

def confirm_commit(message):
    return True

def generate_commit_message(config, backend_index, git_diff, changed_files_content, declined_messages, verbose, log_file):
    return "Commit message"

def get_changed_files(staged):
    return ["file1.txt", "file2.txt"]

def get_git_diff(staged):
    return "git diff"

def main():
    return 0

def parse_args(args):
    parser = argparse.ArgumentParser(description="nlgc CLI")
    return parser.parse_args(args)

def read_file_content(file_path, git_root):
    return "file content"

def run_git_commit(message):
    return 0

class ContextLengthExceededError(Exception):
    pass

class EmptyCommitMessageError(Exception):
    pass

class GitCommandError(Exception):
    pass

class NlgcError(Exception):
    pass