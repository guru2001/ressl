# MCP File Search Server

An MCP (Model Context Protocol) server that provides a tool for searching keywords within files.

## Features

- **Keyword Search Tool**: Search for a specified keyword within a file and get matching lines with line numbers
- Case-insensitive search
- Error handling for file access issues
- Returns formatted results with line numbers

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Run the server:
```bash
python server.py
```

## Usage

The server provides one tool:

### `search_keyword_in_file`

Searches for a keyword within a file and returns all matching lines with their line numbers.

**Parameters:**
- `keyword` (str): The keyword to search for
- `file_path` (str): The path to the file to search in (can be relative or absolute)

**Returns:**
- A formatted string showing all matching lines with line numbers, or an error message if the file cannot be accessed or no matches are found

**Example:**

Using the MCP Inspector or MCP client:

```json
{
  "keyword": "function",
  "file_path": "test_file.txt"
}
```

Or with an absolute path:

```json
{
  "keyword": "Python",
  "file_path": "/Users/guru/mcp_server/test_file.txt"
}
```

**Example Output:**
```
Found 3 match(es) for 'function' in test_file.txt:

Line 5: - function
Line 19: The tool should be able to find keywords like:
Line 23: Multiple occurrences of the same word are also possible.
```

## Testing

A test file `test_file.txt` is included in the repository for testing the keyword search functionality. You can use it to verify the tool works correctly with the MCP Inspector.

## Requirements

- Python >= 3.12
- mcp[cli] >= 1.20.0

## Project Structure

```
mcp_server/
├── server.py          # MCP server implementation
├── test_file.txt      # Test file for keyword search
├── pyproject.toml     # Project dependencies
└── README.md          # This file
```

