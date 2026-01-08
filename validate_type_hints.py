"""Type hints validation utility."""
import os
import ast
import sys
from typing import List, Dict


def check_type_hints(filepath: str) -> List[str]:
    """Check if a Python file has proper type hints.
    
    Args:
        filepath: Path to Python file to check.
    
    Returns:
        List[str]: List of type hint issues found.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            tree = ast.parse(f.read())
    except UnicodeDecodeError:
        with open(filepath, 'r', encoding='latin-1') as f:
            tree = ast.parse(f.read())
    
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if node.name.startswith('_'):
                continue
            if not node.returns:
                issues.append(f'{node.name}: missing return type hint')
            for arg in node.args.args:
                if arg.annotation is None and arg.arg != 'self':
                    issues.append(f'{node.name}: argument {arg.arg} missing type hint')
    
    return issues


def main() -> int:
    """Check all Python files for type hints.
    
    Returns:
        int: 0 if all checks pass, 1 if issues found.
    """
    all_issues = []
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ['venv', '__pycache__', '.git', 'logs']]
        for file in files:
            if file.endswith('.py'):
                filepath = os.path.join(root, file)
                issues = check_type_hints(filepath)
                if issues:
                    for issue in issues:
                        all_issues.append(f'{filepath}: {issue}')
    
    if all_issues:
        for issue in all_issues:
            print(f'WARNING: {issue}')
        return 1
    else:
        print('[OK] All functions have proper type hints')
        return 0


if __name__ == '__main__':
    sys.exit(main())
