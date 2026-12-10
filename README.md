# Optimizing MCP Context for Claude Code

This tutorial demonstrates how to keep MCP tool sets lean and task-specific in Claude Code using `--mcp-config` and `--strict-mcp-config` instead of loading every MCP server in every session.

## The Problem

When using a general [.mcp.json](https://code.claude.com/docs/en/mcp) file with multiple MCP servers, loading all tool definitions up front consumes significant context tokens—and even with Claude Code's MCP Tool Search deferring tool definitions by default (`ENABLE_TOOL_SEARCH`), keeping only the servers a task needs gives the agent fewer tools to choose from and a smaller local attack surface.

## The Solution

Use `--mcp-config` with `--strict-mcp-config` (or disable unused servers via `/mcp`) to load minimal, task-specific MCP configurations.

## Running the Verbose MCP Server (FastMCP 4.2.8)

```bash
uv sync
uv run fastmcp run verbose_mcp_server.py:mcp --transport http --port 8000
```

## Tutorial Steps

### Step 1: [The Verbose MCP Server](https://github.com/emarco177/claude-code-crash-course/commit/6c4c117e6fe7b31ff1e6d5555ac912edb708884a)

Created an intentionally verbose FastMCP 4.2.8 server with excessive tool descriptions to demonstrate token consumption:

- Created [verbose_mcp_server.py](verbose_mcp_server.py) with 20 `@mcp.tool` functions and overly detailed docstrings
- Upgraded to `fastmcp>=4.2.8` with `uv.lock`

### Step 2: [Loading All MCP Servers](https://github.com/emarco177/claude-code-crash-course/commit/16625f7776720c743f439568dcbf66ef78c9fcba)

Added a general [.mcp.json](.mcp.json) configuration loading multiple MCP servers:
- verbose-server (local HTTP on `http://127.0.0.1:8000/mcp`)
- context7
- tavily
- playwright

**Result**: Inspecting `/context` shows deferred tools with Tool Search on by default, and tens of thousands of tokens consumed up front if `ENABLE_TOOL_SEARCH=false`.

### Step 3: [Minimal MCP Configuration](https://github.com/emarco177/claude-code-crash-course/commit/42071faddcf3f907af2459e1e77b11dc69d59395)

Created [.mcp.json.tavily](.mcp.json.tavily) with only the Tavily MCP server for research tasks.

**Usage**:
```bash
claude --mcp-config .mcp.json.tavily --strict-mcp-config
```

**Result**: Only the required MCP server is loaded, ignoring project and user MCP configs.

## Commit Reference

| Step | Commit | Files Changed |
|------|--------|---------------|
| 1. Verbose MCP Server | [6c4c117](https://github.com/emarco177/claude-code-crash-course/commit/6c4c117e6fe7b31ff1e6d5555ac912edb708884a) | `verbose_mcp_server.py`, `main.py`, `pyproject.toml`, `uv.lock` |
| 2. General MCP Config | [16625f7](https://github.com/emarco177/claude-code-crash-course/commit/16625f7776720c743f439568dcbf66ef78c9fcba) | `.mcp.json` |
| 3. Minimal MCP Config | [42071fa](https://github.com/emarco177/claude-code-crash-course/commit/42071faddcf3f907af2459e1e77b11dc69d59395) | `.mcp.json.tavily` |

## Best Practices

- Create task-specific MCP configurations (e.g., `.mcp.json.tavily`, `.mcp.json.testing`)
- Keep tool descriptions concise when building MCP servers
- Use `--mcp-config` + `--strict-mcp-config` (or `/mcp`) to select only the servers needed for each session
- Monitor context usage with `/context`
