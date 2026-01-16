#!/bin/bash
# Installation script for gitai global command

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}Installing gitai command globally...${NC}"

# Create directory for gitai data files
GITAI_DATA_DIR="$HOME/.local/share/gitai"
mkdir -p "$GITAI_DATA_DIR"

# Create the prompt.md file
cat > "$GITAI_DATA_DIR/prompt.md" << 'EOF'
# Cursor Prompt: Atomic Commits Script Generator

Analyze all the current project code and git status to generate a `gitai.sh` file containing all necessary commits to update the repository progressively.

## Objectives

1. **Analyze current state**: Examine all modified, new, and deleted files comparing them with the last commit
2. **Identify logical changes**: Group changes into coherent atomic units based on:
   - Implemented functionality
   - Refactorings
   - Bug fixes
   - Configuration changes
   - Dependency updates
   - Documentation improvements

3. **Generate gitai.sh**: Create a bash script that:
   - Contains an ordered sequence of commits
   - Each commit groups logically related changes
   - Uses descriptive messages following Conventional Commits
   - Progresses from fundamental changes to high-level implementations

## Script Requirements

```bash
#!/bin/bash
# Each commit should follow this structure:

# 1. git add specific related files
# 2. git commit with descriptive message
# 3. Comments explaining the commit's purpose

# Example:
# Initial project configuration
git add package.json tsconfig.json
git commit -m "chore: initialize base project configuration"

# Implement data models
git add src/models/*.ts
git commit -m "feat: add main data models"
```

## Commit Message Format

Use Conventional Commits:
- `feat:` new features
- `fix:` bug fixes
- `refactor:` refactorings without functionality changes
- `docs:` documentation changes
- `style:` formatting, missing semicolons, etc.
- `test:` add or modify tests
- `chore:` build changes, dependencies, configs

**CRITICAL: Avoid special characters in commit messages**
- NEVER use single quotes ('), double quotes ("), backticks (`), or any other
  special characters in commit messages
- Use only alphanumeric characters, spaces, hyphens (-), colons (:), and
  parentheses () when necessary
- Replace any special characters with their plain text equivalents or remove
  them entirely
- Examples of BAD messages:
  - `feat: add "user" authentication` (contains quotes)
  - `fix: handle user's data` (contains apostrophe)
  - `chore: update \`package.json\`` (contains backticks)
- Examples of GOOD messages:
  - `feat: add user authentication`
  - `fix: handle user data`
  - `chore: update package.json`

## Suggested Commit Order

1. Configuration and dependencies
2. Base project structure
3. Models and data types
4. Utilities and helpers
5. Business logic/services
6. Components/views (from simple to complex)
7. Component integration
8. Tests
9. Documentation
10. Final adjustments and optimizations

## Specific Instructions

- **Atomic commits**: Each commit should represent a complete and functional
  change on its own
- **Clear messages**: Explain WHAT changed and WHY (when not obvious)
- **Appropriate size**: Neither too granular nor too broad (ideally 1-15 files
  per commit)
- **Dependencies**: Respect the logical order of dependencies between modules
- **No errors**: Each commit should leave the project in a state without
  compilation errors
- **NO SPECIAL CHARACTERS**: Commit messages MUST NOT contain quotes (' or "),
  backticks (`), apostrophes, or any other special characters that could break
  the bash script. Use only plain ASCII alphanumeric characters, spaces,
  hyphens, colons, and parentheses

## Expected Output

Generate an executable `gitai.sh` file with:
- Shebang at the beginning
- Explanatory comments for each section
- Complete sequence of git add/commit commands
- Final message indicating all changes were committed
EOF

# Create the gitai executable
GITAI_EXEC="$HOME/.local/bin/gitai"
cat > "$GITAI_EXEC" << EOF
#!/bin/bash

# Show help if requested
if [ "\$1" = "--help" ] || [ "\$1" = "-h" ]; then
    cat << 'HELP'
gitai - Atomic Commits Script Generator

DESCRIPTION:
    Analyzes the current project code and git status to generate a gitai.sh
    file containing all necessary commits to update the repository
    progressively.

USAGE:
    gitai [--help]

OPTIONS:
    --help, -h    Show this help message

EXAMPLES:
    gitai         Generate gitai.sh with atomic commits
    gitai --help  Show this help message

For more information, visit the project repository.
HELP
    exit 0
fi

# Get the prompt file location
PROMPT_FILE="\$HOME/.local/share/gitai/prompt.md"

# Check if prompt file exists
if [ ! -f "\$PROMPT_FILE" ]; then
    echo "Error: prompt.md not found at \$PROMPT_FILE"
    exit 1
fi

# Check if cursor is installed
if ! command -v cursor &> /dev/null; then
    echo "Error: cursor command not found. Please install Cursor AI."
    exit 1
fi

# Run cursor agent with the prompt
cursor agent --stream-partial-output --output-format stream-json -p "\$(cat "\$PROMPT_FILE")"
EOF

# Make gitai executable
chmod +x "$GITAI_EXEC"

# Detect user's default shell (not the script's shell)
USER_SHELL="${SHELL##*/}"
SHELL_RC=""
if [ "$USER_SHELL" = "zsh" ]; then
    SHELL_RC="$HOME/.zshrc"
elif [ "$USER_SHELL" = "bash" ]; then
    SHELL_RC="$HOME/.bashrc"
elif [ -f "$HOME/.bash_profile" ]; then
    SHELL_RC="$HOME/.bash_profile"
fi

# Ensure ~/.local/bin exists
LOCAL_BIN="$HOME/.local/bin"
mkdir -p "$LOCAL_BIN"

# Add ~/.local/bin to PATH if not already there
if [[ ":$PATH:" != *":$LOCAL_BIN:"* ]]; then
    if [ -n "$SHELL_RC" ]; then
        # Check if PATH entry already exists in rc file
        if ! grep -q "export PATH.*\.local/bin" "$SHELL_RC" 2>/dev/null; then
            echo "" >> "$SHELL_RC"
            echo '# Added by gitai installer' >> "$SHELL_RC"
            echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$SHELL_RC"
            echo -e "${GREEN}Added ~/.local/bin to PATH in $SHELL_RC${NC}"
            echo -e "${BLUE}Please run: source $SHELL_RC${NC}"
        else
            echo -e "${BLUE}~/.local/bin already in PATH (configured in $SHELL_RC)${NC}"
        fi
    else
        echo -e "${BLUE}Please add this to your shell rc file:${NC}"
        echo 'export PATH="$HOME/.local/bin:$PATH"'
    fi
else
    echo -e "${GREEN}~/.local/bin already in PATH${NC}"
fi

echo -e "${GREEN}✓ gitai command installed successfully!${NC}"
echo -e "${BLUE}Executable: $GITAI_EXEC${NC}"
echo -e "${BLUE}Data directory: $GITAI_DATA_DIR${NC}"
echo -e "${BLUE}Usage: Navigate to your project directory and run 'gitai'${NC}"