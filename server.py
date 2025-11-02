from mcp.server.fastmcp import FastMCP
from pathlib import Path

mcp = FastMCP("file-search")

# --- Tool: Search for keyword in file ---
@mcp.tool()
async def search_keyword_in_file(keyword: str, file_path: str) -> str:
    """Search for a specified keyword within a file and return matching lines with line numbers."""
    try:
        path = Path(file_path)
        
        # Check if file exists
        if not path.exists():
            return f"Error: File not found: {file_path}"
        
        # Check if it's a file
        if not path.is_file():
            return f"Error: Path is not a file: {file_path}"
        
        # Read file and search for keyword
        matches = []
        with open(path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, start=1):
                if keyword.lower() in line.lower():
                    matches.append(f"Line {line_num}: {line.rstrip()}")
        
        if not matches:
            return f"No matches found for keyword '{keyword}' in file: {file_path}"
        
        result = f"Found {len(matches)} match(es) for '{keyword}' in {file_path}:\n\n"
        result += "\n".join(matches)
        return result
        
    except PermissionError:
        return f"Error: Permission denied reading file: {file_path}"
    except Exception as e:
        return f"Error: {str(e)}"

# --- Entry point ---
if __name__ == "__main__":
    mcp.run(transport="stdio")