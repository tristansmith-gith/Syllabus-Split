# Introduction

The NYLT Syllabus Splitter makes it easier for staff members to search for specific events in the Google Drive and get the information they need without opening and navigating through the full 500+ page document.

The program will:

1. Separate the NYLT Syllabus and Staff Dev Guide into its major sections:
    - Administration of the Course
    - Staff Development Guide
    - Syllabus
    - Participant Notebook
2. Further separate the Syllabus into individual events, organized by day.

**Note:** The original PDF will not be modified. A new separated file will be created.

# Usage

This section will walk you through installing and using the program.

## 1. System Requirements

In order for this program to work, you must have the following things installed (approx. 100 MB):

1. Python 3 (to allow your computer use the NYLT Syllabus Splitter program)
2. PyMuPDF (to allow Python to understand PDFs)
3. split.py (the NYLT Syllabus Splitter program)

## 2. Installation

#### Before we start, let’s make sure you know which Operating System you are on.

To check, follow this guide: [https://www.wikihow.com/Check-a-PC-Operating-System](https://www.wikihow.com/Check-a-PC-Operating-System)

### Step 2.1: Open your Command Line Interface.

A “Command Line Interface” is an app that lets you communicate with your computer using “commands” that will be provided for you to copy and paste.

**Note:** This can look scary to those who are unfamiliar, so this guide will explain what each command does.

**On Windows:**

1. Press the Windows key to bring up the search menu.
2. Type “PowerShell” to tell it to open the PowerShell app.
3. Press Enter to launch PowerShell.

**On Mac:**

1. Press Cmd + Space to bring up the Spotlight Search.
2. Type “Terminal” to find the app.
3. Press Return to launch the terminal.

**On Linux:**

1. Press Ctrl + Alt + T

*This may differ by distribution.*

You should see an app launch. Typically it will have a black background, and in the top left, it should say something like this:

```
Last login: Sat Dec 19 18:44:02 on ttys000
tristansmith@Tristans-MacBook-Air ~ % 
```

If you are on a Windows device, it may look a little different.

### Step 2.2: Install Python.

First, let’s check if you have Python installed already. Copy this command and paste it into your PowerShell / Terminal, and then press Enter/Return:

**On Windows:**

```
python --version
```

**On macOS/Linux:**

```
python3 --version
```

If you have it installed, you should see something like this below the command you entered:

```
Python 3.13.0
```

If you see something like that, move on to the next step.

If you don’t, then you will need to install Python. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/) and press the yellow “Download Python” button. Then run the installer.

> **IMPORTANT:** As you go through the installer, look for the **Optional Features** or **Customize Installation** screen during the process. Make sure that **pip** and **tcl/tk and IDLE** are checked before proceeding.
> 

Then, repeat this step to check that it installed correctly.

### Step 2.3: Install PyMuPDF.

First, let’s check if you have PyMuPDF installed already. Copy this command and paste it into your PowerShell / Terminal, and then press Enter/Return:

**On Windows:**

```
python -m pip show pymupdf
```

**On macOS/Linux:**

```
python3 -m pip show pymupdf
```

If you have it installed, you should see something like this below the command you entered:

```
Name: pymupdf
Version: 2.2
Summary: A high performance Python library for data extraction, analysis, conversion & manipulation of PDF (and other) documents.
Home-page: 
Author: Artifex
Author-email: support@artifex.com
License: Dual Licensed - GNU AFFERO GPL 3.0 or Artifex Commercial License
Location: /Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages
Requires: networkx, numpy, onnxruntime, psutil, pymupdf-layout, pymupdf4llm, pymupdf_layout, pyyaml, tabulate
Required-by: pymupdf4llm, pymupdf_layout
```

If you see something like that, move on to the next step.

If you don’t, then you will need to install PyMuPDF. Copy this command and paste it into your PowerShell / Terminal, and then press Enter/Return:

**On Windows:**

```
python -m pip install pymupdf
```

**On macOS/Linux:**

```
python3 -m pip install pymupdf
```

Then, repeat this step to check that it installed correctly.

### Step 2.4: Download the NYLT Syllabus Splitter program.

Click this link to go to GitHub, an online storage system for coding projects: [https://github.com/tristansmith-gith/Syllabus-Split](https://github.com/tristansmith-gith/Syllabus-Split).

Once you are there, press the green `Code` button. Then press “Download Zip”. This will download the NYLT Syllabus Splitter program to your device.

### Step 2.5: Extract the NYLT Syllabus Splitter Program.

Now we need to make the NYLT Syllabus Splitter Program usable. This is done through a process called “Extraction”. To do this, follow these steps:

1. Once the NYLT Syllabus Splitter program is finished downloading, find it in your File Explorer / Finder. It should be called `Syllabus-Split-main.zip`, and will likely be in your `Downloads` folder.
2. Right click it and choose “Extract All” on Windows, or double-click it on macOS to extract the files.
    - This will create a folder called `Syllabus-Split-main` in the same place where `Syllabus-Split-main.zip` is stored in. **That new folder is where a usable version** of the NYLT Syllabus Splitter program **is stored**.

## 3. Using the program

### Step 3.1: Open your Command Line Interface.

If PowerShell / Terminal is still open, skip this step.

If not, reopen your PowerShell / Terminal if you closed it.

**On Windows:**

1. Press the Windows key to bring up the search menu.
2. Type “PowerShell” to tell it to open the PowerShell app.
3. Press Enter to launch PowerShell.

**On Mac:**

1. Press Cmd + Space to bring up the Spotlight Search.
2. Type “Terminal” to find the app.
3. Press Return to launch the terminal.

**On Linux:**

1. Press Ctrl + Alt + T

*This may differ by distribution.*

### Step 3.2: Tell your computer where to find the NYLT Syllabus Splitter program.

In your Command Line Interface, you need to navigate to the file in order to run it. To do this, follow these steps:

1. Locate the folder that contains the usable version of the NYLT Syllabus Splitter program.
    - It should be called `Syllabus-Split-main`.
2. In your Command Line Interface, type `cd` , but don’t press Enter/Return yet.
    - **IMPORTANT:** Make sure to include a space after `cd`.
3. Then drag the `Syllabus-Split-main` folder containing `split.py` into the PowerShell / Terminal window. Then press Enter/Return.
    - If drag-and-drop does not work, you will need to type the folder’s full path. Put quotation marks around any folder names containing spaces. Make it sure it looks like the example below.

> **For example:** If you extracted the usable program in a folder called `Example Folder` on your Desktop, the command might look something like this:
> 
> 
> **On Windows:**
> 
> ```
> cd "C:\Users\YourName\Desktop\Example Folder"
> ```
> 
> **On macOS/Linux:**
> 
> ```
> cd /Users/YourName/Desktop/"Example Folder"
> ```
> 

### Step 3.3: Launch the NYLT Syllabus Splitter program.

To tell Python to run the program, copy this command and paste it into your PowerShell / Terminal, and then press Enter/Return:

**On Windows:**

```
python split.py
```

**On macOS/Linux:**

```
python3 split.py
```

The app should launch.

### Step 3.4: Specify paths

Now that you have the program open, you should see two boxes, one labeled “Syllabus PDF file” and another labeled “Destination folder”.

First, press “Browse” on the “Syllabus PDF file” line. That will open a File Explorer / Finder window. Select the NYLT Syllabus document that you want to split, and then click Open.

> **IMPORTANT: T**he document you select **must contain all four sections** of the full syllabus document: “Administration of the Course”, “SD Guide”, “Syllabus”, and “Participant Notebook”.
> 
> 
> If it contains only the Syllabus part, it will not work. It will not change anything about the original document.
> 

Once you’re done, you should see something like this in the text box:

```
/Users/YourName/Documents/2027 NYLT Syllabus and SD Guide.pdf
```

Next, press “Browse” on the “Destination folder” line. That will open a File Explorer / Finder window. Select the folder where you want to save the separated version of the NYLT Syllabus, and then click Open.

> **Note:** The program will create a folder called “Syllabus Split” **within the Destination Folder** and put it in there.
> 

Once you’re done, you should see something like this in the text box:

```
/Users/YourName/Downloads
```

### Step 3.5: Run it.

Now, press “Split!”. This will run the program and save its results to the specified folder. The progress bar will let you know when it’s done.

Then you can go into the destination folder, and the separated syllabus will be there.

# Troubleshooting

If you run into trouble, find the problem below. If the message on your screen does not match any of these examples, see **Still stuck?** at the bottom of this section.

### Python is not recognized / the command is not found

This usually means your computer cannot find the Python installation.

- **Windows:** Try running `py --version` in PowerShell. If that displays a version number, use `py` instead of `python` in the commands in this guide (for example, `py split.py`).
- **macOS/Linux:** Use `python3` instead of `python`.
- If neither command works, install Python using the instructions above. If you have just installed Python, close PowerShell/Terminal and open it again before trying.
- On Windows, if you are installing Python from [python.org](http://python.org), make sure the installer option to add Python to PATH is selected if it is offered.

### No module named 'fitz' (or PyMuPDF)

This means Python cannot find PyMuPDF, which the program needs to read and split PDF files.

Install it using the same Python command you use to run the program:

- **Windows, if `python` works:**
    
    ```
    python -m pip install pymupdf
    ```
    
- **Windows, if you use `py`:**
    
    ```
    py -m pip install pymupdf
    ```
    
- **macOS/Linux:**
    
    ```
    python3 -m pip install pymupdf
    ```
    

When the installation finishes, try running the program again. If you still see the error, double-check that you installed PyMuPDF using the same command/interpreter that you use to launch `split.py`.

### No module named 'tkinter'

Tkinter is the part of Python that creates the program's window. This message means it is not available in the Python installation you are using.

Install a version of Python that includes Tkinter. After installing it, test it again using the command listed there. If the test window opens, try launching the Syllabus Splitter again.

### Can't open file '[split.py](http://split.py)' / No such file or directory

Your terminal is probably not looking at the folder where `split.py` is saved.

1. Find the folder you extracted from the downloaded ZIP file.
2. Make sure that `split.py` is inside that folder.
3. Repeat the `cd` instructions in **Step 3: Download the program** to move PowerShell/Terminal into that folder.
4. Try running the program again.

Remember: the command needs to be run from the folder containing `split.py`, not from the folder where you saved the original syllabus PDF.

### The program says it cannot find a section, or it does not split the PDF correctly

Make sure you selected the **complete NYLT Syllabus and Staff Dev Guide PDF**. It must contain all four sections:

- Administration of the Course
- SD Guide
- Syllabus
- Participant Notebook

A PDF containing only the Syllabus section will not work. If you selected the complete document and still see this problem, the PDF may have a different layout or wording than the version the program expects.

### I pressed “Split!”, but I cannot find the files

1. Wait for the program to indicate that splitting is complete.
2. Open the destination folder you selected in the program.
3. Look inside the **Syllabus Split** folder that the program created there.
4. If it is not there, check that you selected the destination folder you intended and look for an error message in the program.

Make sure you have permission to save files in the destination folder. If necessary, try choosing a folder such as your Desktop or Documents folder.

### Still stuck?

If none of these suggestions solve the problem, ask the person who shared the Syllabus Splitter with you for help. Include:

- Whether you are using Windows, macOS, or Linux.
- Your Python version (you can check it with the version command used earlier in this guide).
- The **exact error message** displayed. A screenshot can also be helpful.

Please do not send private or confidential documents when reporting a problem. The error message and the information above are usually enough to start troubleshooting.
