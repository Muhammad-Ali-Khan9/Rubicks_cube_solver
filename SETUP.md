# Setup Instructions

## Python Installation

Python is required to run the Rubik's cube solver. Here are the installation options:

### Option 1: Install from python.org (Recommended)

1. Go to https://www.python.org/downloads/
2. Download the latest Python 3.x version
3. **IMPORTANT**: During installation, check the box "Add Python to PATH"
4. Complete the installation
5. Restart your terminal/PowerShell
6. Verify installation: `python --version`

### Option 2: Install from Microsoft Store

1. Open Microsoft Store
2. Search for "Python 3.11" or "Python 3.12"
3. Click "Install"
4. Restart your terminal/PowerShell
5. Verify installation: `python --version`

## Running the Solver

Once Python is installed, you can run the solver in several ways:

### Method 1: Direct Python command
```powershell
python solver.py
```

### Method 2: Using the batch file (Windows)
```powershell
.\run_solver.bat
```

### Method 3: Python launcher (if available)
```powershell
py solver.py
```

## Verifying Installation

Test that Python works:
```powershell
python --version
```

You should see something like:
```
Python 3.11.x
```

## Troubleshooting

### "Python was not found"
- Python is not installed, or
- Python is not in your PATH

**Solution**: Install Python and make sure to check "Add Python to PATH" during installation.

### "Python is not recognized"
- Restart your terminal/PowerShell after installation
- Or manually add Python to PATH in System Environment Variables

### Still having issues?
1. Check if Python is installed: `where.exe python`
2. If it shows a path, try using the full path: `C:\Python3x\python.exe solver.py`
3. Reinstall Python with "Add to PATH" option checked

