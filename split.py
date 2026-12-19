import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import threading
import re
import pymupdf

# main controller
def run(pdf, folder):
    # prepare directory
    save_folder = make_save_folder(folder)
    
    # separate pdfs and get syllabus pdf path.
    with pymupdf.open(pdf) as doc:
        syllabus_path = separate(doc, save_folder)
    
    # split syllabus
    with pymupdf.open(syllabus_path) as doc:
        splitter(doc, save_folder)

# prepare main directory
def make_save_folder(folder):
    folder = find_available_main_folder(folder)
    folder.mkdir()
    return folder

# prepare sub directories
def make_days_folders(folder):
    folder = find_available_days_folder(folder)
    folder.mkdir()
    for day in range(1, 7):
        (folder / f"Day {day}").mkdir()
    return folder

# split the full syllabus into the 4 parts.
def separate(pdf, save_path):
    section_starts = [] # initialize section_starts list
    pages_list = make_list(pdf)  # get pages list
    titles_list = [] # initialize titles list
    
    search_term = "ADMINISTRATION"
    section_starts.append(get_start_page(search_term, pages_list))
    titles_list.append(search_term + " OF THE NYLT COURSE")
    
    search_term = "Staff D ev Gu id e"
    try:
        section_starts.append(get_start_page(search_term, pages_list))
    except ValueError:
        search_term = "Staff Dev Guide"
        section_starts.append(get_start_page(search_term, pages_list))
    titles_list.append("STAFF DEV GUIDE")
    
    search_term = "SYLLABUS"
    section_starts.append(get_start_page(search_term, pages_list))
    titles_list.append(search_term)
    
    search_term = "PARTICIPANT NOTEBOOK"
    section_starts.append(get_start_page(search_term, pages_list))
    titles_list.append(search_term)
    
    # make separated pdfs
    for index, section_start in enumerate(section_starts):
        section_end = get_end_page(index, section_starts, pdf) # get end page
        title = titles_list[index].replace("/", "-") # get title, remove illegal characters
        new_pdf = make_pdf(section_start, section_end, pdf) # make the pdf
        new_pdf.save(save_path / f"{title}.pdf") # save the document to the path
        new_pdf.close()
        
        # save path of syllabus pdf to variable
        if title == "SYLLABUS":
            syllabus_pdf_path = save_path / f"{title}.pdf"
    
    return syllabus_pdf_path

# make and save pdf from specified range.
def make_pdf(start, end, doc):
    new_pdf = pymupdf.open()
    new_pdf.insert_pdf(doc, from_page=start, to_page=end)
    return new_pdf

# save the document to the path
# TO DO: not using this? Try commenting it out and seeing if it works.
def save(document, path, title):
    document.save(path / f"{title}.pdf")
    print("save got used!")

def make_list(doc): # make a list out of each page in the document.
    pages_list = [] # initialize list
    for page in doc:
        txt = page.get_text()
        pages_list.append(txt)
    return pages_list

# get end page
def get_end_page(index, starts_list, doc):
    if index + 1 < len(starts_list):
        end_page = starts_list[index + 1] - 1
    else:
        end_page = len(doc) - 1
    return end_page

# get title
# TO DO: not using this? Try commenting it out and seeing if it works.
def get_title(index, titles_list):
    title = titles_list[index].replace("/", "-") # remove illegal characters
    print("get_title got used!")
    return title

# identify in which page a term first appears.
def get_start_page(term, pages_list):
    # get index of first mention of search term
    found = False
    i = 0
    
    while not found and i < len(pages_list):
        page_text = pages_list[i]
        text_index = page_text.find(term)
        if text_index != -1:
            found = True
        else:
            i += 1
    
    if not found:
        raise ValueError(f"Could not find {term}.")
    
    return i

def get_toc(pages_list, doc):
    start_index = get_start_page("Table of Contents", pages_list)
    end_index = get_toc_end_page(pages_list, start_index)
    toc = make_pdf(start_index, end_index, doc)
    return toc, end_index
    
# return the page numbers of each page passed to it.
def get_page_number(page_text):
    lines = [line.strip() for line in page_text.splitlines() if line.strip()]
    
    return lines[-1] if lines else None

def get_toc_end_page(pages_list, start_index):
    end_index = None # initialize
    
    for i, page in enumerate(pages_list[start_index:], start=start_index):
        if get_page_number(page) == "1":
            end_index = i - 1
            break
    
    if end_index is None:
        raise ValueError("Could not find the beginning of the numbered pages.")
    
    return end_index

def day_split(toc_lines_list):
    search = r"^DAY (ONE|TWO|THREE|FOUR|FIVE|SIX)$" # set search term.
    day_indices = [] # initialize day_indices list.
    day_sections = [] # initialize day_sections list.
    days = [] # initialize days list.
    
    # get indices and save them in the list.
    for index, element in enumerate(toc_lines_list):
        if re.fullmatch(search, element.strip()):
            day_indices.append(index)
    if not day_indices:
        raise ValueError("Could not find any day headings in the Table of Contents.")
    
    for i, start_index in enumerate(day_indices):
        end_index = (
            day_indices[i + 1]
            if i + 1 < len(day_indices)
            else len(toc_lines_list)
        )
        
        section = toc_lines_list[start_index:end_index] # Get lines belonging to this day.
        
        # Keep only event entries.
        events = [
            item for item in section
            if re.search(r'\.{2,}\s*\d+\s*$', item)
        ]
        
        # Add entries and their corresponding day.
        day_sections.extend(events)
        days.extend([f"Day {i + 1}"] * len(events))
    
    return day_sections, days

def sections_page_numbers(day_sections):
    page_numbers = [] # initialize page numbers list
    
    for line in day_sections:
        # Strip trailing whitespace/newline, split on whitespace, take the last token
        page_number = int(line.rstrip().split()[-1])
        page_numbers.append(page_number)
    
    return page_numbers

def sections_titles(day_sections):
    titles = [] # initialize titles list
    
    # fill titles list
    for line in day_sections:
        # Split on 2+ consecutive dots and take the text before them
        title = re.split(r'\.{2,}', line)[0].strip()
        title = title.replace("/", "-") # remove illegal characters
        titles.append(title)
    
    return titles

# split the syllabus into parts. controller.
def splitter(doc, folder):
    # get syllabus pages as text in a list.
    pages_list = make_list(doc)
    
    toc, toc_end_page = get_toc(pages_list, doc) # get table of contents as document
    toc_list = make_list(toc) # get text from toc in a list
    toc_lines_list = "\n".join(toc_list).splitlines() # turn table of contents into list of individual lines.
    day_sections, days = day_split(toc_lines_list) # split the table of contents by day. these lists correspond by index.
    
    # save pdfs
    page_numbers = sections_page_numbers(day_sections) # get page numbers that start each section
    titles = sections_titles(day_sections) # get the titles
    
    # prepare directory
    folder = make_days_folders(folder)
    
    # get pdf page ranges, then make pdfs out of them.
    for i, page_number in enumerate(page_numbers):
        # get page start
        page_range_start = toc_end_page + page_number
        
        # get page end
        page_range_end = (
            page_numbers[i + 1] - 1 + toc_end_page
            if i + 1 < len(page_numbers)
            else len(doc) - 1
        )
        
        title = titles[i] # get corresponding title
        day = days[i] # get corresponding day
        
        # make pdf
        new_pdf = make_pdf(page_range_start, page_range_end, doc)
        new_pdf.save(folder / day / f"{title}.pdf")
        new_pdf.close()

def find_available_main_folder(folder):
    destination_folder = Path(folder)
    
    test = destination_folder / "Syllabus Split"
    counter = 1
    
    while test.exists():
        test = destination_folder / f"Syllabus Split ({counter})"
        counter += 1
    
    return test

def find_available_days_folder(folder):
    destination_folder = Path(folder)
    
    test = destination_folder / "Events"
    counter = 1
    
    while test.exists():
        test = destination_folder / f"Events ({counter})"
        counter += 1
    
    return test

# GUI

class GUI:
    
    def __init__(self, root):
        # configure root window
        self.root = root
        self.root.update_idletasks()
        self.root.title("NYLT Syllabus Splitter")
        
        # configure variables
        self.source_path = tk.StringVar()
        self.save_path = tk.StringVar()
        self.status = tk.StringVar(value="Select a PDF to begin.")
        
        # build ui
        self._build_ui()
        self.root.geometry(f"900x{self.root.winfo_reqheight()}")
    
    def _build_ui(self):
        # file pickers
        top = tk.Frame(self.root, padx=10, pady=10)
        top.pack(fill=tk.X)
        
        self.top_label = tk.Label(top, text="Select a Syllabus PDF file and destination folder to get started.", anchor=tk.CENTER, relief="raised")
        self.top_label.pack(fill=tk.X, pady=(0, 8))
        
        paths = tk.Frame(top)
        paths.pack(fill=tk.X)
        paths.columnconfigure(1, weight=1)
        
        tk.Label(paths, text="Syllabus PDF file:").grid(row=0, column=0, sticky=tk.W, pady=3)
        tk.Entry(paths, textvariable=self.source_path).grid(row=0, column=1, sticky=tk.EW, padx=8)
        tk.Button(paths, text="Browse...", command=self.browse_pdf).grid(row=0, column=2)
        
        tk.Label(paths, text="Destination folder:").grid(row=1, column=0, sticky=tk.W, pady=3)
        tk.Entry(paths, textvariable=self.save_path).grid(row=1, column=1, sticky=tk.EW, padx=8)
        tk.Button(paths, text="Browse...", command=self.browse_folder).grid(row=1, column=2)
        
        # buttons
        btn_frame = tk.Frame(top)
        btn_frame.pack(fill=tk.X, pady=(8, 0))
        self.run_button = tk.Button(btn_frame, text="Split!", command=self.start_split)
        self.run_button.pack(side=tk.LEFT)
        
        self.progress = ttk.Progressbar(top, mode="indeterminate")
        self.progress.pack(fill=tk.X, pady=(8, 4))

        tk.Label(top, textvariable=self.status, anchor=tk.W, foreground="gray40").pack(fill=tk.X)
    
    # get user-specified paths
    def browse_pdf(self):
        path = filedialog.askopenfilename(
            title="Select PDF",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        if path:
            self.source_path.set(path)
            self.status.set("Select a destination folder.")
    
    def browse_folder(self):
        path = filedialog.askdirectory(
            title="Select Folder",
        )
        if path:
            self.save_path.set(path)
            self.status.set("Ready.")
    
    def start_split(self):
        pdf = self.source_path.get().strip()
        folder = self.save_path.get().strip()
        
        # check if the user specified everything properly.
        if not pdf or not Path(pdf).is_file():
            messagebox.showerror("Missing PDF", "Choose a PDF file first.")
            return
        if not folder or not Path(folder).is_dir():
            messagebox.showerror("Missing folder", "Choose a destination folder.")
            return
        
        # confirm the splitting started.
        self.run_button.config(state=tk.DISABLED) # stop the user from spamming the button.
        self.progress.configure(mode="indeterminate")
        self.progress.state(["!disabled"]) # start progress bar.
        self.progress.start(12)
        
        # split the pdf in a separate thread.
        threading.Thread(
            target=self._splitter,
            args=(pdf, folder),
            daemon=True
        ).start()
    
    def _splitter(self, pdf, folder):
        try:
            self.root.after(0, lambda: self.status.set("Working...")) # confirm success.
            run(pdf, folder)
            self.root.after(0, lambda: self.status.set("Done!")) # confirm success.
        
        except Exception as e:
            error_message = str(e)
            self.root.after(0, lambda: messagebox.showerror("Error", error_message)) # show error.
            self.root.after(0, lambda: self.status.set("Ready."))
        
        finally:
            self.root.after(0, self._done) # reset GUI.
            
    def _done(self):
        self.run_button.config(state=tk.NORMAL) # reenable the button.
        self.progress.stop() # stop the progress bar.
        self.progress.configure(mode="determinate", value=0)
        self.progress.state(["disabled"])

def main():
    root = tk.Tk()
    GUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()