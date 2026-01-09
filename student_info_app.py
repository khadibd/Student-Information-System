# -*- coding: utf-8 -*-
"""
Created on Sun Dec 24 17:52:05 2019

@author: Bouadi Khadija
"""


import tkinter as tk
from tkinter import messagebox
import csv

class StudentInfoApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Student Information System")

        # Label at the top of the window
        self.header_label = tk.Label(master, text="HOME", font=("Helvetica", 16, "bold"))
        self.header_label.grid(row=0, column=0, columnspan=3, pady=10)

        # Buttons and entries for CNE
        self.add_button = tk.Button(master, text="Add", command=self.add_student_window)
        self.add_button.grid(row=1, column=0, padx=5, pady=10)

        self.cne_label1 = tk.Label(master, text="CNE:")
        self.cne_label1.grid(row=2, column=0, padx=5, pady=10)

        self.cne_entry1 = tk.Entry(master)
        self.cne_entry1.grid(row=2, column=1, padx=5, pady=10)

        self.display_button = tk.Button(master, text="Display", command=self.display_student_information)
        self.display_button.grid(row=2, column=2, padx=5, pady=10)

        self.cne_label2 = tk.Label(master, text="CNE:")
        self.cne_label2.grid(row=3, column=0, padx=5, pady=10)

        self.cne_entry2 = tk.Entry(master)
        self.cne_entry2.grid(row=3, column=1, padx=5, pady=10)

        self.delete_button = tk.Button(master, text="Delete", command=self.delete_student_information)
        self.delete_button.grid(row=3, column=2, padx=5, pady=10)

        # CSV file name
        self.csv_file = 'student_data.csv'

    def add_student_window(self):
        # Create a new window for adding a student
        add_window = tk.Toplevel(self.master)
        add_window.title("ADD STUDENT")

        # Labels and Entry for name, CNE, and filiere
        tk.Label(add_window, text="Nom:").grid(row=0, column=0, padx=5, pady=10)
        name_entry = tk.Entry(add_window)
        name_entry.grid(row=0, column=1, padx=5, pady=10)

        tk.Label(add_window, text="CNE:").grid(row=1, column=0, padx=5, pady=10)
        cne_entry = tk.Entry(add_window)
        cne_entry.grid(row=1, column=1, padx=5, pady=10)

        tk.Label(add_window, text="Filiere:").grid(row=2, column=0, padx=5, pady=10)
        filiere_entry = tk.Entry(add_window)
        filiere_entry.grid(row=2, column=1, padx=5, pady=10)

        # Button to add the student
        add_button = tk.Button(add_window, text="Add", command=lambda: self.add_student(name_entry.get(), cne_entry.get(), filiere_entry.get()))
        add_button.grid(row=3, column=0, columnspan=2, pady=10)

    def add_student(self, name, cne, filiere):
        # Implement the logic to add a student (CRUD - Create)
        if name and cne and filiere:
            student_data = {'Nom': name, 'CNE': cne, 'Filière': filiere}
            self.write_to_csv(student_data)
            messagebox.showinfo("Add Student", "Student added successfully.")
        else:
            messagebox.showwarning("Add Student", "Please enter all required information.")

    def display_student_information(self):
        # Implement the logic to display student information
        cne = self.cne_entry1.get()
        if cne:
            student_data = self.get_student_by_cne(cne)
            if student_data:
                # Create a new window to display student information
                info_window = tk.Toplevel(self.master)
                info_window.title("Student Information")

                # Display student information in the new window
                tk.Label(info_window, text=f"Nom: {student_data['Nom']}").pack()
                tk.Label(info_window, text=f"CNE: {student_data['CNE']}").pack()
                tk.Label(info_window, text=f"Filière: {student_data['Filière']}").pack()

                # Button to update student information
                update_button = tk.Button(info_window, text="Update", command=lambda: self.update_student_window(student_data))
                update_button.pack()
            else:
                messagebox.showwarning("Display Student Information", "Student not found.")
        else:
            messagebox.showwarning("Display Student Information", "Please enter CNE.")

    def update_student_window(self, student_data):
        # Create a new window for updating student information
        update_window = tk.Toplevel(self.master)
        update_window.title("UPDATE STUDENT")

        # Labels and Entry for name, CNE, and filiere
        tk.Label(update_window, text="Nom:").grid(row=0, column=0, padx=5, pady=10)
        name_entry = tk.Entry(update_window)
        name_entry.insert(0, student_data['Nom'])
        name_entry.grid(row=0, column=1, padx=5, pady=10)

        tk.Label(update_window, text="CNE:").grid(row=1, column=0, padx=5, pady=10)
        cne_entry = tk.Entry(update_window)
        cne_entry.insert(0, student_data['CNE'])
        cne_entry.grid(row=1, column=1, padx=5, pady=10)

        tk.Label(update_window, text="Filiere:").grid(row=2, column=0, padx=5, pady=10)
        filiere_entry = tk.Entry(update_window)
        filiere_entry.insert(0, student_data['Filière'])
        filiere_entry.grid(row=2, column=1, padx=5, pady=10)

        # Button to update the student information
        update_button = tk.Button(update_window, text="Update", command=lambda: self.update_student(student_data['CNE'], name_entry.get(), cne_entry.get(), filiere_entry.get()))
        update_button.grid(row=3, column=0, columnspan=2, pady=10)

    def update_student(self, cne, name, new_cne, filiere):
        # Implement the logic to update a student's information (CRUD - Update)
        if name and cne and new_cne and filiere:
            updated_data = {'Nom': name, 'CNE': new_cne, 'Filière': filiere}

            rows = []
            with open(self.csv_file, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row['CNE'] == cne:
                        rows.append(updated_data)
                    else:
                        rows.append(row)

            with open(self.csv_file, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=reader.fieldnames)
                writer.writeheader()
                writer.writerows(rows)

            messagebox.showinfo("Update Student", "Student updated successfully.")
        else:
            messagebox.showwarning("Update Student", "Please enter all required information.")

    def get_student_by_cne(self, cne):
        # Retrieve student information based on CNE
        with open(self.csv_file, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['CNE'] == cne:
                    return row
        return None

    def delete_student_information(self):
        # Implement the logic to delete a student (CRUD - Delete)
        cne = self.cne_entry2.get()
        if cne:
            self.delete_from_csv(cne)
            messagebox.showinfo("Delete Student", "Student deleted successfully.")
        else:
            messagebox.showwarning("Delete Student", "Please enter CNE.")

    def write_to_csv(self, data):
        with open(self.csv_file, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=data.keys())
            if file.tell() == 0:
                writer.writeheader()  # Write the header if the file is empty
            writer.writerow(data)

    def delete_from_csv(self, cne):
        rows = []
        with open(self.csv_file, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['CNE'] != cne:
                    rows.append(row)

        with open(self.csv_file, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=reader.fieldnames)
            writer.writeheader()
            writer.writerows(rows)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentInfoApp(root)
    root.mainloop()
