# timeleft-cli ⏳

A tiny command-line tool that tells you **how far through the current year you are**, with a **progress bar**, a **panic message** for days remaining, and a **death quote**. No arguments, no setup fuss: just run `timeleft`.

## Demo
```
$ timeleft

📅 Year Progress: 65.4%
[█████████████████-------------] 239 / 365 days

😱 Panic Mode: Only 126 days left in 2025!

💭 Death Quote:
It is not that we have a short time to live, but that we waste a lot of it. – Seneca
```

> Uses your system local date. Includes *today* in the progress.

---

## Install (from GitHub)

**Option A — one-liner (no clone):**
```bash
pipx install git+https://github.com/YOUR_USERNAME/timeleft-cli.git
```
> Recommended. `pipx` installs Python CLIs cleanly and makes the `timeleft` command available globally.

**Option B — clone + install locally:**
```bash
git clone https://github.com/YOUR_USERNAME/timeleft-cli.git
cd timeleft-cli
pip install .
```

> If you don't have `pipx`, install with:
>
> macOS/Linux:
> ```bash
> python3 -m pip install --user pipx
> python3 -m pipx ensurepath
> ```
> Windows (PowerShell):
> ```powershell
> py -m pip install --user pipx
> py -m pipx ensurepath
> ```

---

## Usage

Just run:
```bash
timeleft
```

**Env var:** If your terminal doesn't render emojis well:
```bash
TIMELEFT_NO_EMOJI=1 timeleft
```

---

## Why include today?
Counting the current day usually matches how people feel about progress. On Dec 31, progress shows 100% (365/365 on a non-leap year).

---

## Uninstall
If installed with `pipx`:
```bash
pipx uninstall timeleft-cli
```
If installed with `pip` in a venv:
```bash
pip uninstall timeleft-cli
```

---

## Contributing
- Add quotes to `timeleft.py` (`QUOTES` list).
- Keep output minimal: percentage, bar, panic line, quote.
- No external dependencies, please.

## License
MIT
