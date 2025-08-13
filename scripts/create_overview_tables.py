#!/usr/bin/env python3

import re
from pathlib import Path
from typing import List, Literal, Union


def get_corrections_dirs() -> tuple[Path, Path]:
    """Return the paths to the corrections and corrections_era directories."""
    # Find the docs directory from the script location
    script_dir = Path(__file__).resolve().parent
    docs_dir = script_dir.parent / "docs"

    corrections_dir = docs_dir / "corrections"
    corrections_era_dir = docs_dir / "corrections_era"

    if not corrections_dir.exists():
        raise FileNotFoundError(f"Corrections directory not found: {corrections_dir}")

    if not corrections_era_dir.exists():
        raise FileNotFoundError(
            f"Corrections_era directory not found: {corrections_era_dir}"
        )

    return corrections_dir, corrections_era_dir


def get_last_update(path: Path) -> Union[str, Literal["N/A", "latest", "main"]]:
    """Get the highest eight-digit numbered directory in the given path."""
    date_dirs: List[str] = []

    # Check if path exists
    if not path.exists():
        return "N/A"

    # Find all eight-digit directories
    for item in path.iterdir():
        if item.is_dir() and re.match(r"^\d{8}$", item.name):
            date_dirs.append(item.name)

    if not date_dirs:
        # If no eight-digit directory found, look for "latest"
        if (path / "latest").exists() and (path / "latest").is_dir():
            return "latest"
        # Look for "main" as fallback
        elif (path / "main").exists() and (path / "main").is_dir():
            return "main"
        else:
            return "N/A"

    # Return the highest (most recent) date directory
    return max(date_dirs)


def create_index_file(directory: Path) -> None:
    """Create or update an index.md file with a table of subdirectories and their last updates."""
    # Get the directory name for the heading
    dir_name = directory.name

    # Path to the index.md file
    index_file = directory / "index.md"

    # Find all subdirectories that represent eras/campaigns
    era_dirs = [d for d in directory.iterdir() if d.is_dir() and d.name != "index.md"]

    if not era_dirs:
        print(f"No subdirectories found in {directory}, skipping")
        return

    # Prepare the content of the index.md file
    content = f"# {dir_name}\n\n"
    content += "| Era/campaign | Last update |\n"
    content += "| :----------- | :---------- |\n"

    # Add a row for each era/campaign
    for era_dir in sorted(era_dirs):
        era_name = era_dir.name
        last_update = get_last_update(era_dir)

        # For linking, check if there's a specific directory to link to
        link_path = ""
        if last_update != "N/A":
            if last_update == "latest" or last_update == "main":
                link_path = f"{era_name}/{last_update}/index.md"
            else:
                link_path = f"{era_name}/{last_update}/index.md"

        # Add the row to the table
        if link_path:
            content += f"| [{era_name}]({link_path}) | {last_update} |\n"
        else:
            content += f"| {era_name} | {last_update} |\n"

    # Write the content to the index.md file
    with open(index_file, "w") as f:
        f.write(content)

    print(f"Created/updated index file: {index_file}")


def create_main_index_file(corrections_dir: Path) -> None:
    """Create the main index.md file in the corrections directory with a summary table of all POGs."""
    # Path to the index.md file
    index_file = corrections_dir / "index.md"

    # Prepare the content of the index.md file
    content = "# Corrections by POG\n\n"
    content += "| POG | Era/campaign | Last update |\n"
    content += "| :-- | :----------- | :---------- |\n"

    # Find all POG directories
    pog_dirs = [d for d in corrections_dir.iterdir() if d.is_dir()]

    # Sort POG directories
    pog_dirs.sort()

    # For each POG directory, add its era/campaigns to the table
    for pog_dir in pog_dirs:
        pog_name = pog_dir.name

        # Find era directories
        era_dirs = [d for d in pog_dir.iterdir() if d.is_dir()]
        if not era_dirs:
            continue

        # Sort era directories
        era_dirs.sort()

        # Add each era to the table
        for era_dir in era_dirs:
            era_name = era_dir.name
            last_update = get_last_update(era_dir)

            # For linking, check if there's a specific directory to link to
            link_path = ""
            if last_update != "N/A":
                if last_update == "latest" or last_update == "main":
                    link_path = f"{pog_name}/{era_name}/{last_update}/index.md"
                else:
                    link_path = f"{pog_name}/{era_name}/{last_update}/index.md"

            # Add the row to the table
            if link_path:
                content += f"| [{pog_name}]({pog_name}/index.md) | [{era_name}]({link_path}) | {last_update} |\n"
            else:
                content += f"| [{pog_name}]({pog_name}/index.md) | {era_name} | {last_update} |\n"

    # Write the content to the index.md file
    with open(index_file, "w") as f:
        f.write(content)

    print(f"Created/updated main index file: {index_file}")


def create_era_index_file(directory: Path) -> None:
    """Create or update an index.md file for era directories with a table of POGs and their last updates."""
    # Get the directory name for the heading
    dir_name = directory.name

    # Path to the index.md file
    index_file = directory / "index.md"

    # Find all subdirectories that represent POGs
    pog_dirs = [d for d in directory.iterdir() if d.is_dir() and d.name != "index.md"]

    if not pog_dirs:
        print(f"No subdirectories found in {directory}, skipping")
        return

    # Prepare the content of the index.md file
    content = f"# {dir_name}\n\n"
    content += "| POG | Last update |\n"
    content += "| :-- | :---------- |\n"

    # Add a row for each POG
    for pog_dir in sorted(pog_dirs):
        pog_name = pog_dir.name
        last_update = get_last_update(pog_dir)

        # For linking, check if there's a specific directory to link to
        link_path = ""
        if last_update != "N/A":
            if last_update == "latest" or last_update == "main":
                link_path = f"{pog_name}/{last_update}/index.md"
            else:
                link_path = f"{pog_name}/{last_update}/index.md"

        # Add the row to the table
        if link_path:
            content += f"| [{pog_name}]({link_path}) | {last_update} |\n"
        else:
            content += f"| {pog_name} | {last_update} |\n"

    # Write the content to the index.md file
    with open(index_file, "w") as f:
        f.write(content)

    print(f"Created/updated era index file: {index_file}")


def create_era_main_index_file(corrections_era_dir: Path) -> None:
    """Create the main index.md file in the corrections_era directory with a summary table of all eras."""
    # Path to the index.md file
    index_file = corrections_era_dir / "index.md"

    # Prepare the content of the index.md file
    content = "# Corrections by Era\n\n"
    content += "| Era/campaign | POG | Last update |\n"
    content += "| :----------- | :-- | :---------- |\n"

    # Find all Era directories
    era_dirs = [d for d in corrections_era_dir.iterdir() if d.is_dir()]

    # Sort Era directories
    era_dirs.sort()

    # For each Era directory, add its POGs to the table
    for era_dir in era_dirs:
        era_name = era_dir.name

        # Find POG directories
        pog_dirs = [d for d in era_dir.iterdir() if d.is_dir()]
        if not pog_dirs:
            continue

        # Sort POG directories
        pog_dirs.sort()

        # Add each POG to the table
        for pog_dir in pog_dirs:
            pog_name = pog_dir.name
            last_update = get_last_update(pog_dir)

            # For linking, check if there's a specific directory to link to
            link_path = ""
            if last_update != "N/A":
                if last_update == "latest" or last_update == "main":
                    link_path = f"{era_name}/{pog_name}/{last_update}/index.md"
                else:
                    link_path = f"{era_name}/{pog_name}/{last_update}/index.md"

            # Add the row to the table
            if link_path:
                content += f"| [{era_name}]({era_name}/index.md) | [{pog_name}]({link_path}) | {last_update} |\n"
            else:
                content += f"| [{era_name}]({era_name}/index.md) | {pog_name} | {last_update} |\n"

    # Write the content to the index.md file
    with open(index_file, "w") as f:
        f.write(content)

    print(f"Created/updated corrections_era main index file: {index_file}")


def create_nav_file(directory: Path) -> None:
    """Create a .nav.yml file in the specified directory with descending sort direction."""
    nav_file = directory / ".nav.yml"
    content = "sort:\n  direction: desc\n"

    with open(nav_file, "w") as f:
        f.write(content)

    print(f"Created/updated .nav.yml file in: {directory}")


def process_corrections_directory(corrections_dir: Path) -> None:
    """Process the corrections directory structure and create all necessary files."""
    print(f"\nProcessing corrections directory: {corrections_dir}")

    # Create main index.md file for corrections
    create_main_index_file(corrections_dir)

    # Process each POG directory in corrections
    for pog_dir in corrections_dir.iterdir():
        if pog_dir.is_dir():
            print(f"Processing directory: {pog_dir}")
            create_index_file(pog_dir)

            # Create .nav.yml in the POG directory
            create_nav_file(pog_dir)

            # Create .nav.yml files in each era directory under the POG
            for era_dir in pog_dir.iterdir():
                if era_dir.is_dir():
                    create_nav_file(era_dir)


def create_summary_main_index_file(corrections_era_dir: Path) -> None:
    """Create the summary main index.md file in the root directory with a summary table of all LHC runs, eras and POG content."""

    # Path to the index.md file
    docs_root_dir = corrections_era_dir.parent
    index_file = f"{docs_root_dir}/index.md"

    # Prepare the content of the index.md file
    content = r"""---
hide:
  - navigation
  - toc
  - footer
---

# CMS Analysis Metadata Documentation

You have found the CMS Analysis Metadata documentation pages!

Above, you’ll find links ([Corrections by POG](corrections/) and [Corrections by era](corrections_era/)) to historical Correctionlib JSON files organized by POG and by era.

**For a quick search of the latest Correctionlib JSON files—sorted by era, campaign, and POG—please use the tables below.**



"""

    # Find all Era directories
    era_dirs = [d for d in corrections_era_dir.iterdir() if d.is_dir()]

    # Sort Era directories
    era_dirs.sort()

    nested_content = {}

    # For each Era directory, add its POGs to the table
    for era_dir in era_dirs:
        era_name = era_dir.name
        lhc_run, era, campaign, nano_version = era_name.split("-")
        era_campaing = f"{era}-{campaign}"
        if lhc_run not in nested_content:
            nested_content[lhc_run] = {}

        if era_campaing not in nested_content[lhc_run]:
            nested_content[lhc_run][era_campaing] = {
                "nano_version": nano_version,
                "pog_last_files": {
                    "LUM": None,
                    "EGM": None,
                    "MUO": None,
                    "JME": None,
                    "TAU": None,
                    "BTV": None,
                },
            }

        # Find POG directories
        pog_dirs = [d for d in era_dir.iterdir() if d.is_dir()]
        if not pog_dirs:
            continue

        # Sort POG directories
        pog_dirs.sort()

        # Add each POG to the table
        for pog_dir in pog_dirs:
            pog_name = pog_dir.name
            last_update = get_last_update(pog_dir)

            # For linking, check if there's a specific directory to link to
            last_link = ""
            if last_update != "N/A":
                if last_update == "latest" or last_update == "main":
                    last_link = f"{era_name}/{pog_name}/{last_update}/index.md"
                else:
                    last_link = f"{era_name}/{pog_name}/{last_update}/index.md"

            # Collect link to last correction
            if last_link != "":
                nested_content[lhc_run][era_campaing]["pog_last_files"][pog_name] = (
                    last_link
                )

    for lhc_run in sorted(nested_content.keys(), reverse=True):
        content += f'=== "{lhc_run}"\n\n'
        for era_campaing in sorted(nested_content[lhc_run].keys(), reverse=True):
            content += f'    === "{era_campaing}"\n\n'
            content += f'        NanoAOD version: {nested_content[lhc_run][era_campaing]["nano_version"]}"\n'
            content += "\n\n"
            content += "\n\n"
            content += f'        <div class="grid cards" markdown>\n\n'
            content += f"        </div>\n\n\n"

    # Write the content to the index.md file
    with open(index_file, "w") as f:
        f.write(content + str(nested_content))

    print(f"Created summary corrections index file: {index_file}")


def process_corrections_era_directory(corrections_era_dir: Path) -> None:
    """Process the corrections_era directory structure and create all necessary files."""
    print(f"\nProcessing corrections_era directory: {corrections_era_dir}")

    # Create main (summary of latest) index.md file
    create_summary_main_index_file(corrections_era_dir)

    # Create main index.md file for corrections_era
    create_era_main_index_file(corrections_era_dir)

    # Process each Era directory in corrections_era
    for era_dir in corrections_era_dir.iterdir():
        if era_dir.is_dir():
            print(f"Processing directory: {era_dir}")
            create_era_index_file(era_dir)

            # Create .nav.yml in the Era directory
            create_nav_file(era_dir)

            # Create .nav.yml files in each POG directory under the Era
            for pog_dir in era_dir.iterdir():
                if pog_dir.is_dir():
                    create_nav_file(pog_dir)


def main() -> None:
    """Main function to create/update all files in both corrections and corrections_era directories."""
    corrections_dir, corrections_era_dir = get_corrections_dirs()

    # Process both directory structures
    process_corrections_directory(corrections_dir)
    process_corrections_era_directory(corrections_era_dir)


if __name__ == "__main__":
    main()
