# Bulk File Renamer Tool 🔄

A powerful and user-friendly command-line tool for bulk renaming files in any directory. This tool provides a safe and intuitive way to rename multiple files at once with preview, sorting options, and undo functionality.

## ✨ Features

- **📁 Directory Scanning**: Automatically scans and lists files from any directory
- **🎯 Smart Sorting**: Sort files by name, type, date, or size before renaming
- **🎨 Custom Naming**: Create custom naming patterns with prefix, main name, and suffix
- **👀 Change Preview**: Preview all changes before applying them
- **🔄 Undo Functionality**: Revert to original filenames if needed
- **✅ Safe Operation**: Confirmation required before making any changes
- **📊 Progress Tracking**: Real-time feedback and success/failure reporting

## 📋 Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses only built-in Python modules)

## 🚀 Installation

1. **Clone or download** the project files
2. **Navigate** to the project directory
3. **Run** the tool:

```bash
python script.py
```
⚠️ Important Notes

Backup your files before using this tool

The tool only processes files (not directories)

File extensions are preserved during renaming

Undo information is saved in changes_names.txt in the script directory

Case-sensitive file systems may affect rename operations


🔧 Technical Details

Built with pure Python (no external dependencies)

Uses os module for file operations

Implements error handling for common file issues

Maintains undo capability through change tracking

