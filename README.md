# API Sanity Check Driver Script

CLI for submitting tasks and running sanity checks against the sanity check API.

## Requirements

- Python 3
- `requests`: `pip install requests`

## Upload folder

You can create an **`upload`** folder **in the directory you have this script** (same folder as `sanity-cont-check.py`):

```
project-directory/   (folder where you run the script)
├── sanity-cont-check.py
└── upload/          ← put your task .zip files here
```

The script will also create `upload/` automatically if it doesn’t exist.

## Usage

1. Place your task `.zip` file(s) in the `upload/` folder.
2. Run the script:

   ```bash
   python3 sanity-cont-check.py
   ```

3. Use the menu:
   - **1** — Submit task (pick a .zip from `upload/`)
   - **2** — Trigger evaluation (sanity, oracle, nop, contamination)
   - **3** — Check task status
   - **4** — Fetch results
   - **5** — Delete task
   - **6** — Exit

**Typical flow:** Submit (1) → Trigger evaluation (2) → Check status (3) → Fetch results (4).

After submitting, you can reuse the current task_id by pressing Enter when asked for `task_id` in options 2–5.

## Quick task verification

| Step | Action        | What to do                                      |
|------|---------------|--------------------------------------------------|
| 1    | Add .zip      | Put task .zip in `upload/`                       |
| 2    | Submit        | Run script → option **1** → select file         |
| 3    | Evaluate      | Option **2** (Enter to use current task_id)      |
| 4    | Status        | Option **3** until evaluation is done           |
| 5    | Results       | Option **4** to get results                      |
