# Introduction

The NYLT Syllabus Splitter takes the full NYLT syllabus PDF and creates separate PDF files for its major sections and individual syllabus events. This allows staff members to search for specific events in the Google Drive and get the information they need without opening and navigating through the full 500-ish page document.

To run it, you will need the full “NYLT Syllabus and Staff Dev Guide” (that is, the document containing the Administration of the Course, SD Guide, Syllabus, and Participant Notebook sections). You will also need to ensure that you have the right things installed on your computer.

You should expect to, when you press the “Split!” button, see the program create a folder called “Syllabus Split” that contains all four sections of the document, as well as another folder within it called “Events” containing the individual events in the syllabus, organized by day.

The original “NYLT Syllabus and Staff Dev Guide” file will not be changed.

A more detailed description of how to run it is written below.

## Features

The NYLT Syllabus Splitter will:

1. Separate the NYLT Syllabus and Staff Dev Guide into individual sections.
2. Create new documents out of those sections and save them to the output folder.
3. Read the Syllabus section and identify each individual event.
4. Separate the Syllabus into individual events.
5. Create new documents out of those sections and save them to the output folder, organized by day.

At no point are actual files edited. This program only creates new files using the input document as a source. The original PDF is not modified. The program creates its output in the destination folder you choose.

# Usage

This section will explain:

1. The program’s dependencies that you must have installed for it to work,
2. How to install those dependencies as well as the program itself,
3. How to use the program, and what to expect.

This section will walk you through downloading the dependencies, then downloading the code, and then using it.

## 1. Dependencies

In order for this program to work, you must have the following things installed:

1. Python 3 (the language the code is written in)
2. PyMuPDF (for processing PDF documents)
3. Tkinter (for the graphical interface)
4. split.py (the code itself)
5. Somewhere to run it (Windows: PowerShell, macOS/Linux: Terminal)

## 2. Installation Guide

This is a step-by-step walkthrough of how to prepare to run the code. The next section will go over how to actually run the program.

#### Before we start, let’s make sure you know which Operating System you are on.

This installation guide requires you to know which Operating System you are using. To check, follow this guide: [https://www.wikihow.com/Check-a-PC-Operating-System](https://www.wikihow.com/Check-a-PC-Operating-System)

### Step 1: Open your Terminal.

These steps will be executed on commands, which are provided in this guide for you to copy and paste. It can look scary to those who are unfamiliar with it, but this guide explains what each command does so you know what’s going on.

**On Windows:**

1. Press Win to bring up the search menu.
2. Type “PowerShell” to tell it to open the PowerShell app.
3. Press Enter to actually launch PowerShell.

**On Mac:**

1. Press Cmd + Space to bring up the Spotlight Search.
2. Type “Terminal” to find the Terminal app.
3. Press Enter to launch the terminal.

**On Linux:**

1. Press Ctrl + Alt + T

*This may differ by distribution.*

You should see an app launch. Typically it will have a black background, and in the top left, it should say something like this:

```
Last login: Sat Dec 19 18:44:02 on ttys000
tristansmith@Tristans-MacBook-Air ~ % 
```

If you are on a Windows device, it may look a little different.

### Step 2: Check your installations.

Let’s make sure that your device is ready to run the NYLT Syllabus Splitter.

#### First, let’s check if you have Python installed already.

Copy this command and paste it into your PowerShell / Terminal:

**On Windows:**

```
python --version
```

**On Linux/macOS:**

```
python3 --version
```

Then press Enter to execute the command. This will check the version of Python that you have installed.

If you have it installed, you should see it say something like this below the command you entered:

```
Python 3.13.0
```

If you see something like that, great! You have Python installed.

If it says something about the command not being recognized, then you will need to install Python. To do that, go to [https://www.python.org/downloads/](https://www.python.org/downloads/) and press the yellow “Download Python _____” button (the underscores are to indicate that there will be a version number there). Download that, and then run the installer.

Make sure that as you go through the installer, you make sure that you are also installing `pip` and `tkinter`. They are usually included by default, but depending on your operating system and installer, they may need to be selected first. To do this, look for the **Optional Features** or **Customize Installation** screen during the Python installation process. Make sure that **pip** and **tcl/tk and IDLE** are checked before proceeding. You may see something different on macOS/Linux.

This will install Python on your device. Once it’s done, run the version checking command (provided above) again, and you should see a version number pop up instead of the error message.

#### Next, let’s check if you have `pip` installed too.

`pip` is a Python package manager, which usually comes included with Python. What that means is that it lets us install one of the other dependencies, PyMuPDF, since it doesn’t come included with Python.

To check if `pip` is installed, copy this command and paste it into your PowerShell / Terminal:

**On Windows:**

```
python -m pip --version
```

**On Linux/macOS:**

```
python3 -m pip --version
```

Then press Enter to execute the command. This will show you where `pip` is installed, if you have it.

If you have it installed, you should see it say something like this below the command you entered:

```
pip 26.3.1 from /Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/site-packages/pip (python 3.13)
```

If you see something like that, great! You have `pip` installed.

If not, then you’ll need to install `pip`. To do this, copy this command and paste it into your PowerShell / Terminal:

**On Windows:**

```
python -m ensurepip --upgrade
```

**On Linux/macOS:**

```
python3 -m ensurepip --upgrade
```

On Linux, `ensurepip` may not be available. If this command fails, try

```
sudo apt install python3-pip
```

Then press Enter to execute the command. This will install `pip` on your system.

Then just make sure it installed correctly. Run the version checking command (provided above) again, and you should see the expected output.

#### Next, let’s check if you have PyMuPDF installed.

PyMuPDF is a python library which allows the user to work with PDF documents. Think of it like teaching Python how to read and make PDF documents! It’s a set of tools that you give Python, and those tools allow the NYLT Syllabus Splitter to work.

To check if you have PyMuPDF installed, copy this command and paste it into your PowerShell / Terminal:

**On Windows:**

```
python -m pip show pymupdf
```

**On Linux/macOS:**

```
python3 -m pip show pymupdf
```

Then press Enter to execute the command. This will check the version of PyMuPDF that you have installed.

If you have it installed, you should see it say something like this below the command you entered:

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

If you see something like that, great! You have PyMuPDF installed. Note that your version number may be different, which is perfectly fine.

If you didn’t get that, then you will need to install PyMuPDF. To do that, we will use `pip`.

To install PyMuPDF, copy this command and paste it into your PowerShell / Terminal:

**On Windows:**

```
python -m pip install pymupdf
```

**On Linux/macOS:**

```
python3 -m pip install pymupdf
```

Then press Enter to execute the command. This will install PyMuPDF. Once it’s done, run `python -m pip show pymupdf` for Windows or `python3 -m pip show pymupdf` for Linus/macOS again, and you should see a version number pop up instead of the error message.

#### Next, let’s check if you have Tkinter installed.

Tkinter is another python library which gives Python the tools to build the window that you’ll be interacting with when you run the program. It makes it more approachable for the average user.

Tkinter comes with most Python installations, but it’s possible that you don’t have it anyway. To check if you have Tkinter installed, copy this command and paste it into your PowerShell / Terminal:

**On Windows:**

```
python -m tkinter
```

**On Linux/macOS:**

```
python3 -m tkinter
```

Then press Enter to execute the command. This will test whether Tkinter is installed by opening a small test window.

If you have it installed, you should see a new window pop up titled `tk` that has some text with the version number and a special character, as well as some buttons.

If you see that, great! You have Tkinter installed.

If that doesn’t work, then you’ll need to install it.

- On Windows, If you installed Python from [python.org](http://python.org/), open its installer again, but this time, select **Modify**, and ensure **tcl/tk and IDLE** is selected.
- On macOS, you may need to install a different Python version that comes with Tkinter.
- On Ubunto/Debian-based Linux distributions, copy this command and paste it into your Terminal: `sudo apt install python3-tk`, and then press enter. This may ask for your computer’s password.

#### Finally, download the code.

On [the GitHub repository in your browser](https://github.com/tristansmith-gith/Syllabus-Split), press the green `Code` button. Then press “Download Zip”. This will download the code to your device.

Once its finished downloading, find it in your File Explorer / Finder and choose “Extract All” on Windows, or double-click it on macOS to extract the files. This will make the code usable.

Now you are ready to run the program!

## 3. Using the program

This is a step-by-step walkthrough of how to run the code.

#### Launch the program

First, reopen your PowerShell / Terminal if you closed it. We will launch the app using a command here.

Next, you need to tell your computer where the file is located. To do this, follow these steps:

1. Find the `split.py` file you downloaded.
2. Open the folder containing `split.py`.
3. In the PowerShell / Terminal window, type `cd`  (make sure to include a space after `cd`, but don't press Enter yet).
4. Drag the folder containing `split.py` into the PowerShell / Terminal window. Your computer will automatically fill in the folder's location.
    1. If drag-and-drop does not work, you will need to type the folder’s full path. Put quotation marks around any folder names containing spaces. Make it look like the example below.
5. Press Enter.

**For example:** If you saved `split.py` in a folder called `Example Folder` on your Desktop, the command might look something like this:

**On Windows:**

```
cd "C:\Users\YourName\Desktop\Example Folder"
```

**On Linux/macOS:**

```
cd /Users/YourName/Desktop/"Example Folder"
```

You're now in the correct folder!

Next, copy this command and paste it into your PowerShell / Terminal:

**On Windows:**

```
python split.py
```

**On Linux/macOS:**

```
python3 split.py
```

Then press Enter to execute the command. This will tell Python to run the program. The app will then launch.

#### Specify paths

Now that you have the program open, you should see two boxes, one labeled “Syllabus PDF” and another labeled “Destination Folder”.

First, press “Browse” on the “Syllabus PDF” line. That will open a window where you can tell the program which NYLT Syllabus you want to separate. Navigate to where you have the NYLT Syllabus document saved, select it, and click Open.

> **IMPORTANT: T**he document you select **must contain all four sections** of the full syllabus document: “Administration of the Course”, “SD Guide”, “Syllabus”, and “Participant Notebook”.
> 
> 
> If it contains only the Syllabus part, it will not work. It will not change anything about the original document, it will only tell you that it couldn’t find something and then do nothing.
> 

Once you’re done, you should see something like this in the white box:

```
/Users/username/Documents/2027 NYLT Syllabus and SD Guide.pdf
```

Next, press “Browse” on the “Destination Folder” line. That will open a window where you can tell the program where you want to save the separated version of the NYLT Syllabus. Navigate to the folder where you want to save the separated syllabus, and then click open.

Note that the program will create a folder called “Syllabus Split” *within the Destination Folder* and put its output in there. This is to help avoid clutter.

Once you’re done, you should see something like this in the white box:

```
/Users/username/Downloads
```

#### Run it!

Now, press “Split!”. This will run the program and save its results to the specified folder. The progress bar will run to show you that it’s working, and when it’s done, the gray text underneath it will say so. Once it’s done, you can go into the destination folder and the separated syllabus will be there!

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

Follow the instructions in the **Tkinter** part of the installation guide above for your operating system. After installing it, test it again using the command listed there. If the test window opens, try launching the Syllabus Splitter again.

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
