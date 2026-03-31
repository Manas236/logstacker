import os
import re
import datetime
from typing import List, Optional, Tuple, Generator

def get_log_files(root_dir: str, extensions: List[str]) -> Generator[str, None, None]:
    """Recursively yields file paths matching the provided extensions."""
    for root, _, files in os.walk(root_dir):
        for file in files:
            if any(file.endswith(ext) for ext in extensions):
                yield os.path.join(root, file)

def parse_timestamp(line: str, pattern: str) -> Optional[datetime.datetime]:
    """Parses a timestamp from a line using a regex pattern."""
    match = re.search(pattern, line)
    if match:
        try:
            return datetime.datetime.strptime(match.group(0), "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None
    return None

def filter_lines(lines: List[str], keywords: List[str], exclude: bool = False) -> List[str]:
    """Filters lines based on keyword presence."""
    if not keywords:
        return lines
    
    filtered = []
    for line in lines:
        contains = any(k in line for k in keywords)
        if exclude:
            if not contains:
                filtered.append(line)
        else:
            if contains:
                filtered.append(line)
    return filtered

def sort_logs(log_entries: List[Tuple[datetime.datetime, str]]) -> List[str]:
    """Sorts log entries chronologically by timestamp."""
    log_entries.sort(key=lambda x: x[0])
    return [entry[1] for entry in log_entries]

def validate_directory(path: str) -> bool:
    """Checks if the provided path is a valid readable directory."""
    return os.path.isdir(path) and os.access(path, os.R_OK)

def format_log_entry(file_path: str, line: str) -> str:
    """Prepends file source to a log line for traceability."""
    filename = os.path.basename(file_path)
    return f"[{filename}] {line.strip()}"