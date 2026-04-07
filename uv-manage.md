# Managing the Environment with `uv`

## Setting Up the Environment

1. **Install `uv`**:
   ```bash
   pip install uv
   ```

2. **Initialize the Environment**:
   ```bash
   uv init
   ```

3. **Add Dependencies**:
   ```bash
   uv add flask flask-sqlalchemy markdown pytest
   ```

4. **Activate the Environment**:
   ```bash
   uv activate
   ```

5. **Run the Application**:
   ```bash
   uv run python run.py
   ```

## Managing Dependencies

- To add a new dependency:
  ```bash
  uv add <package-name>
  ```

- To remove a dependency:
  ```bash
  uv remove <package-name>
  ```

- To list all dependencies:
  ```bash
  uv list
  ```

## Exporting Dependencies

- To export the environment for others:
  ```bash
  uv export > requirements.txt
  ```

## Notes
- Ensure `uv` is installed globally or in a base Python environment.
- Use `uv` commands to manage dependencies instead of directly modifying `requirements.txt`.
- Always include `markdown` and `pytest` for logging and testing support.