#!/usr/bin/env python3
"""Convert Simplified Chinese to Traditional Chinese in TypeScript files."""

import os
import re
from pathlib import Path
from opencc import OpenCC

# Initialize converter (TW variant = Traditional Chinese)
cc = OpenCC('s2tw')

# File extensions to process
EXTENSIONS = {'.ts', '.tsx', '.js', '.jsx'}

# String literal patterns
# Match both single and double quoted strings, including template literals
STRING_PATTERNS = [
    # Double quoted: "..."
    re.compile(r'"([^"\\]*(?:\\.[^"\\]*)*)"'),
    # Single quoted: '...'
    re.compile(r"'([^'\\]*(?:\\.[^'\\]*)*)'"),
    # Template literals: `...`
    re.compile(r'`([^`\\]*(?:\\.[^`\\]*)*)`'),
]

# Chinese character pattern
HAS_CHINESE = re.compile(r'[\u4e00-\u9fff]')

# Words to NEVER convert (these are technical terms, variable names, etc.)
SKIP_WORDS = {
    # Common technical terms that shouldn't change
    'ms', 'MB', 'GB', 'KB', 'GB', 'TB', 'PB',
    'API', 'CLI', 'UI', 'URL', 'URI', 'JSON', 'HTML', 'CSS', 'JS', 'TS',
    'SDK', 'PID', 'CPU', 'RAM', 'ROM', 'SSD', 'HDD', 'GPU',
    'ID', 'IP', 'MAC', 'UUID',
    '2FA', 'MFA', 'SSO', 'OAuth', 'JWT', 'SAML',
    'HTTP', 'HTTPS', 'TCP', 'UDP', 'DNS', 'DHCP', 'VPN',
    'REST', 'GraphQL', 'gRPC',
    'UTC', 'GMT', 'EST', 'CST', 'PST',
    'UTF-8', 'UTF-16', 'ASCII', 'Unicode',
    'npm', 'node', 'python', 'java', 'go', 'rust',
    'docker', 'kubernetes', 'k8s',
    'CI', 'CD', 'DevOps', 'GitOps',
    'AI', 'ML', 'DL', 'NLP', 'LLM', 'RAG',
    'IoT', '5G', 'WiFi', 'Bluetooth',
    'PDF', 'CSV', 'XML', 'YAML', 'TOML', 'INI',
    'SQL', 'NoSQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Redis',
    'AWS', 'Azure', 'GCP', 'Heroku',
    'GUI', 'CLI', 'TUI', 'API',
    'SSR', 'CSR', 'SPA', 'PWA',
    'SEO', 'SSR', 'SSG',
    'iOS', 'Android', 'Windows', 'Linux', 'macOS',
    'OpenClaw', 'Openclaw',
}

def has_chinese(text):
    """Check if text contains Chinese characters."""
    return HAS_CHINESE.search(text) is not None

def convert_text(text):
    """Convert Simplified Chinese to Traditional Chinese."""
    if not has_chinese(text):
        return text
    return cc.convert(text)

def process_content(content):
    """Process file content, converting Chinese strings only."""
    result = content
    
    for pattern in STRING_PATTERNS:
        def replace_func(match):
            original = match.group(0)
            inner = match.group(1)
            
            # Skip if no Chinese characters
            if not has_chinese(inner):
                return original
            
            # Skip if it looks like a technical identifier (mostly ASCII with occasional Chinese)
            # Heuristic: if mostly ASCII letters/numbers/symbols, skip
            ascii_ratio = sum(1 for c in inner if ord(c) < 128) / max(len(inner), 1)
            if ascii_ratio > 0.8:
                return original
            
            # Convert Chinese text
            converted = convert_text(inner)
            # Reconstruct the string
            quote = original[0]
            return quote + converted + quote
        
        result = pattern.sub(replace_func, result)
    
    return result

def process_file(filepath):
    """Process a single file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        converted = process_content(content)
        
        if converted != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(converted)
            return True
        return False
    except Exception as e:
        print(f"  ERROR: {filepath}: {e}")
        return False

def main():
    src_dir = Path(r"C:\Users\user\.openclaw\workspace\openclaw-control-center-new\src")
    
    total_files = 0
    modified_files = 0
    
    for root, dirs, files in os.walk(src_dir):
        # Skip node_modules and .git
        dirs[:] = [d for d in dirs if d not in {'node_modules', '.git', 'dist'}]
        
        for filename in files:
            ext = os.path.splitext(filename)[1].lower()
            if ext in EXTENSIONS:
                filepath = os.path.join(root, filename)
                total_files += 1
                
                if process_file(filepath):
                    modified_files += 1
                    print(f"  MODIFIED: {filepath}")
    
    print(f"\nTotal files scanned: {total_files}")
    print(f"Files modified: {modified_files}")

if __name__ == "__main__":
    main()
