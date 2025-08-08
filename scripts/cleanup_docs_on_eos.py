#!/usr/bin/env python3

import os
import sys
import argparse
from pathlib import Path
import gitlab
from typing import Set, Tuple, Any

def get_gitlab_project(repo_path: str) -> Any:
    """Connect to GitLab and get project."""
    gl = gitlab.Gitlab('https://gitlab.cern.ch', private_token=os.getenv('GITLAB_TOKEN'))
    try:
        project = gl.projects.get(repo_path)
        return project
    except gitlab.exceptions.GitlabGetError:
        print(f"Error: Repository {repo_path} not found")
        sys.exit(1)

def get_branches_and_tags(project: Any) -> Tuple[Set[str], Set[str]]:
    """Get all branches and tags from GitLab project."""
    branches = {branch.name for branch in project.branches.list(all=True)}
    tags = {tag.name for tag in project.tags.list(all=True)}
    return branches, tags

def get_local_path(base_path: Path, repo_path: str) -> Path:
    """Convert GitLab repo path to local directory path."""
    # Remove cms-analysis-metadata from the path if present
    local_path = Path(repo_path.replace('cms-analysis-metadata/', ''))
    return base_path / 'docs/corrections' / local_path

def get_local_directories(base_path: Path, repo_path: str) -> Set[str]:
    """Get all directories in the local path."""
    full_path = get_local_path(base_path, repo_path)
    if not full_path.exists():
        return set()
    return {d.name for d in full_path.iterdir() if d.is_dir()}

def is_git_repo(path: Path) -> bool:
    """Check if the given path is inside a git repository."""
    try:
        result = os.system(f"cd {path} && git rev-parse --is-inside-work-tree > /dev/null 2>&1")
        return result == 0
    except Exception:
        return False

def cleanup_directories(base_path: Path, repo_path: str, 
                       valid_names: Set[str], local_dirs: Set[str], dry_run: bool = False) -> None:
    """Remove directories that don't correspond to branches or tags."""
    full_path = get_local_path(base_path, repo_path)
    is_git = is_git_repo(base_path)
    
    for dir_name in local_dirs - valid_names:
        dir_to_remove = full_path / dir_name
        if dry_run:
            if is_git:
                print(f"Would git remove directory: {dir_to_remove}")
            else:
                print(f"Would remove directory: {dir_to_remove}")
        else:
            print(f"Removing invalid directory: {dir_to_remove}")
            try:
                if is_git:
                    os.system(f"git -C {base_path} rm -rf {dir_to_remove}")
                else:
                    os.system(f"rm -rf {dir_to_remove}")
            except Exception as e:
                print(f"Error removing directory {dir_to_remove}: {e}")

def parse_repo_file(file_path: str) -> list[tuple[str, str]]:
    """Parse repository file and return list of (repo_path, target_dir) tuples."""
    result = []
    with open(file_path) as f:
        for line in f:
            # Skip empty lines and comments
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            # Split into repo_path and optional target_dir
            parts = line.split()
            repo_path = parts[0]
            target_dir = parts[1] if len(parts) > 1 else None
            result.append((repo_path, target_dir))
    return result

def process_single_repo(repo_path: str, base_path: Path, dry_run: bool) -> None:
    """Process a single repository."""
    if 'GITLAB_TOKEN' not in os.environ:
        print("Error: GITLAB_TOKEN environment variable not set")
        sys.exit(1)

    # Get GitLab project
    project = get_gitlab_project(repo_path)
    
    # Get branches and tags from GitLab
    branches, tags = get_branches_and_tags(project)
    valid_names = branches | tags
    
    # Check if directory exists
    full_path = get_local_path(base_path, repo_path)
    if not full_path.exists():
        print(f"\nError: Directory not found: {full_path}")
        return

    # Get local directories
    local_dirs = get_local_directories(base_path, repo_path)
    
    # Print status for each branch and tag
    print(f"\nProcessing repository: {repo_path}")
    print("\nBranches:")
    for branch in sorted(branches):
        status = "exists" if branch in local_dirs else "missing"
        print(f"  {branch}: {status}")
    
    print("\nTags:")
    for tag in sorted(tags):
        status = "exists" if tag in local_dirs else "missing"
        print(f"  {tag}: {status}")
    
    # Check for and remove invalid directories
    invalid_dirs = local_dirs - valid_names
    if invalid_dirs:
        print("\nFound invalid directories:")
        for dir_name in sorted(invalid_dirs):
            print(f"  {dir_name}")
        cleanup_directories(base_path, repo_path, valid_names, local_dirs, dry_run)
    else:
        print("\nNo invalid directories found")

def main():
    parser = argparse.ArgumentParser(description='Cleanup documentation directories based on GitLab branches/tags')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo-path', 
                      help='GitLab repository path (e.g., cms-analysis-metadata/TAU/Run2-2016preVFP-UL-NanoAODv9)')
    group.add_argument('--repo-file',
                      help='File containing list of repository paths')
    parser.add_argument('--base-path', type=Path, 
                        default='/eos/user/c/cmsmeta/docs',
                        help='Base path for documentation directories')
    parser.add_argument('--dry-run', action='store_true',
                        help='Only print what would be done without actually removing directories')
    
    args = parser.parse_args()

    if args.repo_path:
        process_single_repo(args.repo_path, args.base_path, args.dry_run)
    else:
        repos = parse_repo_file(args.repo_file)
        changes_made = False
        for repo_path, target_dir in repos:
            # Process repository (using target_dir if provided)
            process_single_repo(repo_path, args.base_path, args.dry_run)
            if not args.dry_run and is_git_repo(args.base_path):
                changes_made = True
        
        # Commit changes if we're in a git repo and changes were made
        if changes_made and not args.dry_run:
            print("\nCommitting changes...")
            os.system(f'git -C {args.base_path} commit -m "Cleanup invalid documentation directories"')

if __name__ == '__main__':
    main()
