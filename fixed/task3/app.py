import glob
import os
import re
import subprocess

# Allowlist of safe file extensions permitted in the archive
ALLOWED_EXTENSIONS = {".txt", ".log", ".csv", ".json", ".md"}

# Shell metacharacters, redirections, and newlines blocked in inputs
FORBIDDEN_CHARS_RE = re.compile(r"[;&|`$><\r\n]")


def _is_valid_pattern(pattern: str) -> bool:
    # Ensure pattern is a non-empty string without shell metacharacters or newlines
    return bool(pattern) and isinstance(pattern, str) and not FORBIDDEN_CHARS_RE.search(pattern)


def _is_valid_output_name(out: str) -> bool:
    # Reject empty/non-string names or names containing forbidden shell/control characters
    if not out or not isinstance(out, str):
        return False
    if FORBIDDEN_CHARS_RE.search(out):
        return False
    # Restrict archive output filenames to gzipped tar extensions
    return out.endswith((".tar.gz", ".tgz"))


def _has_allowed_extension(filepath: str) -> bool:
    # Extract the file extension case-insensitively and check against the allowlist
    _, ext = os.path.splitext(filepath)
    return ext.lower() in ALLOWED_EXTENSIONS


def compress(pattern: str, out: str = "out.tar.gz") -> int:
    # Validate both the glob pattern and the output archive name before touching files
    if not _is_valid_pattern(pattern) or not _is_valid_output_name(out):
        return 1

    # Expand the glob pattern and keep only regular files (exclude directories/non-files)
    matched_files = [p for p in glob.glob(pattern) if os.path.isfile(p)]
    if not matched_files:
        return 1

    # Require every matched file to have an approved extension before archiving
    if not all(_has_allowed_extension(filepath) for filepath in matched_files):
        return 1

    # Pass arguments as a list (shell=False by default) to prevent command injection
    cmd = ["tar", "-czf", out, *matched_files]
    result = subprocess.run(cmd, check=False, text=True, capture_output=True)
    return result.returncode