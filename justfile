set shell := ["bash", "-eu", "-o", "pipefail", "-c"]

run_dir := ".run"
backend_pid := run_dir / "backend.pid"
frontend_pid := run_dir / "frontend.pid"

default:
    @just --list

# Install all local dependencies.
install:
    cd backend && just sync
    pnpm install

# Start backend and frontend in the background.
start:
    @mkdir -p {{run_dir}}/logs
    @if [ -f {{backend_pid}} ] && kill -0 "$(cat {{backend_pid}})" 2>/dev/null; then \
        echo "Backend already running on pid $(cat {{backend_pid}})"; \
    else \
        nohup uv --directory backend run uvicorn ingredient_helper.main:app --host 127.0.0.1 --port 8000 > {{run_dir}}/logs/backend.log 2>&1 & echo $! > {{backend_pid}}; \
        echo "Started backend on http://127.0.0.1:8000"; \
    fi
    @if [ -f {{frontend_pid}} ] && kill -0 "$(cat {{frontend_pid}})" 2>/dev/null; then \
        echo "Frontend already running on pid $(cat {{frontend_pid}})"; \
    else \
        nohup pnpm --filter ingredient-helper-frontend dev --host 127.0.0.1 --port 5173 > {{run_dir}}/logs/frontend.log 2>&1 & echo $! > {{frontend_pid}}; \
        echo "Started frontend on http://127.0.0.1:5173"; \
    fi

# Stop background dev servers started by `just start`.
stop:
    @for item in "backend:{{backend_pid}}" "frontend:{{frontend_pid}}"; do \
        name="${item%%:*}"; \
        pid_file="${item#*:}"; \
        if [ -f "$pid_file" ]; then \
            pid="$(cat "$pid_file")"; \
            if kill -0 "$pid" 2>/dev/null; then \
                kill "$pid"; \
                echo "Stopped $name on pid $pid"; \
            else \
                echo "$name was not running"; \
            fi; \
            rm -f "$pid_file"; \
        else \
            echo "$name was not running"; \
        fi; \
    done

# Show background dev server status.
status:
    @for item in "backend|{{backend_pid}}|http://127.0.0.1:8000/health" "frontend|{{frontend_pid}}|http://127.0.0.1:5173"; do \
        IFS='|' read -r name pid_file url <<< "$item"; \
        if [ -f "$pid_file" ] && kill -0 "$(cat "$pid_file")" 2>/dev/null; then \
            echo "$name running on pid $(cat "$pid_file") ($url)"; \
        else \
            echo "$name stopped"; \
        fi; \
    done

# Tail backend or frontend logs from `just start`.
logs service="backend":
    @tail -f {{run_dir}}/logs/{{service}}.log

# Run all tests.
test:
    cd backend && just test

# Run all lightweight lint/static checks currently configured.
lint:
    cd backend && just lint
    cd frontend && just lint

# Build all buildable apps.
build:
    cd frontend && just build

# Run the standard pre-finish checks.
check:
    just test
    just lint
    just build

# Show a PR-style summary of changes from the merge base with main.
pr-summary base="main":
    @git rev-parse --verify --quiet {{base}}^{commit} >/dev/null
    git diff --stat {{base}}...HEAD
    @echo
    git diff --name-status {{base}}...HEAD

# Open Meld for a PR-style directory diff from the merge base with main.
pr-difftool base="main":
    @command -v meld >/dev/null || { echo "meld is not installed or not on PATH."; echo "Fedora: sudo dnf install meld"; exit 1; }
    @git rev-parse --verify --quiet {{base}}^{commit} >/dev/null
    @branch="$(git branch --show-current)"; \
        GIT_DIFFTOOL_LEFT_LABEL="{{base}}" \
        GIT_DIFFTOOL_RIGHT_LABEL="${branch:-HEAD}" \
        git difftool --dir-diff --no-prompt {{base}}...HEAD

# Run backend API in the foreground.
backend-dev:
    cd backend && just dev

# Run frontend dev server in the foreground.
frontend-dev:
    cd frontend && just dev
