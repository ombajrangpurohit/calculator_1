import tkinter as tk
from tkinter import ttk
import math
import numpy as np  # Add this import at the top

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("400x600")  # Increased size for more buttons
        self.root.resizable(False, False)
        
        # Configure style
        self.style = ttk.Style()
        self.style.configure('Calculator.TButton',
                           font=('Arial', 10),
                           padding=5)
        
        # Display
        self.display_var = tk.StringVar(value="0")
        self.display = ttk.Entry(root,
                               textvariable=self.display_var,
                               font=('Arial', 24),
                               justify='right',
                               state='readonly')
        self.display.grid(row=0, column=0, columnspan=5, padx=5, pady=5, sticky='nsew')
        
        # Scientific buttons configuration
        self.buttons = [
            ('C', 1, 0), ('±', 1, 1), ('%', 1, 2), ('/', 1, 3), ('DEL', 1, 4),
            ('sin', 2, 0), ('cos', 2, 1), ('tan', 2, 2), ('*', 2, 3), ('(', 2, 4),
            ('asin', 3, 0), ('acos', 3, 1), ('atan', 3, 2), ('-', 3, 3), (')', 3, 4),
            ('π', 4, 0), ('e', 4, 1), ('log', 4, 2), ('+', 4, 3), ('^', 4, 4),
            ('7', 5, 0), ('8', 5, 1), ('9', 5, 2), ('√', 5, 3), ('^2', 5, 4),
            ('4', 6, 0), ('5', 6, 1), ('6', 6, 2), ('!', 6, 3), ('1/x', 6, 4),
            ('1', 7, 0), ('2', 7, 1), ('3', 7, 2), ('ln', 7, 3), ('|x|', 7, 4),
            ('0', 8, 0, 2), ('.', 8, 2), ('=', 8, 3), ('Sys\nEq', 8, 4)  # Added Sys Eq button
        ]
        
        # Create buttons
        for btn_text, row, col, *span in self.buttons:
            columnspan = span[0] if span else 1
            button = ttk.Button(root,
                              text=btn_text,
                              style='Calculator.TButton',
                              command=lambda x=btn_text: self.button_click(x))
            button.grid(row=row, column=col, columnspan=columnspan,
                       padx=2, pady=2, sticky='nsew')
        
        # Configure grid weights
        for i in range(9):
            root.grid_rowconfigure(i, weight=1)
        for i in range(5):
            root.grid_columnconfigure(i, weight=1)
            
        self.current_number = "0"
        self.previous_number = None
        self.operation = None
        self.start_new_number = True
        
        # Add after self.start_new_number initialization
        self.is_system_mode = False
        self.system_equations = []

    def calculate_scientific(self, operation, value):
        try:
            num = float(value)
            if operation == 'sin':
                return str(math.sin(math.radians(num)))
            elif operation == 'cos':
                return str(math.cos(math.radians(num)))
            elif operation == 'tan':
                return str(math.tan(math.radians(num)))
            elif operation == 'asin':
                return str(math.degrees(math.asin(num)))
            elif operation == 'acos':
                return str(math.degrees(math.acos(num)))
            elif operation == 'atan':
                return str(math.degrees(math.atan(num)))
            elif operation == 'log':
                return str(math.log10(num))
            elif operation == 'ln':
                return str(math.log(num))
            elif operation == '!':
                return str(math.factorial(int(num)))
            elif operation == '1/x':
                return str(1/num)
            elif operation == '|x|':
                return str(abs(num))
        except:
            return "Error"

    def solve_system(self):
        """Solve system of linear equations with step-by-step solution"""
        try:
            eq_window = tk.Toplevel(self.root)
            eq_window.title("Solve System of Equations")
            eq_window.geometry("800x600")  # Increased size for solution steps

            # Main container with scrollbar
            main_container = ttk.Frame(eq_window)
            main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

            # Left side - Input
            input_frame = ttk.LabelFrame(main_container, text="Input System")
            input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

            # Right side - Solution steps
            solution_frame = ttk.LabelFrame(main_container, text="Solution Steps")
            solution_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

            # Add scrollbar for solution steps
            solution_scroll = ttk.Scrollbar(solution_frame)
            solution_scroll.pack(side=tk.RIGHT, fill=tk.Y)
            
            solution_text = tk.Text(solution_frame, wrap=tk.WORD, width=40, 
                                  yscrollcommand=solution_scroll.set)
            solution_text.pack(fill=tk.BOTH, expand=True)
            solution_scroll.config(command=solution_text.yview)

            # System size selection
            size_frame = ttk.Frame(input_frame)
            size_frame.pack(pady=5)
            ttk.Label(size_frame, text="Select system size: ").pack(side=tk.LEFT)
            size_var = tk.StringVar(value="2")
            size_combo = ttk.Combobox(size_frame, textvariable=size_var, 
                                     values=["2", "3", "4"], width=5)
            size_combo.pack(side=tk.LEFT)

            entries_frame = ttk.Frame(input_frame)
            entries_frame.pack(pady=5, fill=tk.BOTH)

            entries = []
            equation_frames = []

            def create_equation_entries(size):
                # Clear existing entries
                for frame in equation_frames:
                    frame.destroy()
                entries.clear()
                solution_text.delete(1.0, tk.END)

                # Create new entries based on size
                variables = ['x', 'y', 'z', 'w'][:int(size)]
                
                for i in range(int(size)):
                    eq_frame = ttk.Frame(entries_frame)
                    eq_frame.pack(pady=5)
                    equation_frames.append(eq_frame)
                    eq_entries = []

                    # Create entries for each variable
                    for j, var in enumerate(variables):
                        eq_entries.append(ttk.Entry(eq_frame, width=5))
                        eq_entries[-1].pack(side=tk.LEFT, padx=2)
                        if j < len(variables) - 1:
                            ttk.Label(eq_frame, text=f"{var} +").pack(side=tk.LEFT)
                        else:
                            ttk.Label(eq_frame, text=f"{var} =").pack(side=tk.LEFT)

                    # Constant term
                    eq_entries.append(ttk.Entry(eq_frame, width=5))
                    eq_entries[-1].pack(side=tk.LEFT, padx=2)
                    entries.append(eq_entries)

            def add_solution_step(step_text):
                solution_text.insert(tk.END, step_text + "\n\n")
                solution_text.see(tk.END)

            def calculate_system():
                try:
                    solution_text.delete(1.0, tk.END)
                    size = int(size_var.get())
                    
                    # Get and display the system
                    add_solution_step("Original System:")
                    coeffs = []
                    constants = []
                    for i, entry_row in enumerate(entries):
                        row_coeffs = [float(entry.get()) for entry in entry_row[:-1]]
                        constant = float(entry_row[-1].get())
                        coeffs.append(row_coeffs)
                        constants.append(constant)
                        
                        # Display equation
                        eq_str = " + ".join(f"{coeff}{'xyzw'[j]}" 
                                          for j, coeff in enumerate(row_coeffs))
                        eq_str += f" = {constant}"
                        add_solution_step(f"Equation {i+1}: {eq_str}")

                    # Convert to numpy arrays
                    A = np.array(coeffs)
                    b = np.array(constants)

                    # Display matrix form
                    add_solution_step("\nMatrix Form [A|b]:")
                    augmented = np.column_stack((A, b))
                    add_solution_step(str(augmented))

                    # Solve using numpy
                    solution = np.linalg.solve(A, b)

                    # Display determinant
                    det = np.linalg.det(A)
                    add_solution_step(f"\nDeterminant of coefficient matrix: {det:.4f}")

                    # Display solution
                    add_solution_step("\nSolution:")
                    variables = ['x', 'y', 'z', 'w'][:size]
                    result = []
                    for var, val in zip(variables, solution):
                        result.append(f"{var} = {val:.4f}")
                        add_solution_step(f"{var} = {val:.4f}")

                    # Verify solution
                    add_solution_step("\nVerification:")
                    verification = np.allclose(np.dot(A, solution), b)
                    add_solution_step(f"Solution verified: {verification}")

                    # Update calculator display
                    self.current_number = "\n".join(result)
                    self.display_var.set(self.current_number)

                except np.linalg.LinAlgError as e:
                    add_solution_step("Error: System has no unique solution")
                    tk.messagebox.showerror("Error", "System has no unique solution")
                except Exception as e:
                    add_solution_step(f"Error: {str(e)}")
                    tk.messagebox.showerror("Error", f"Invalid input: {str(e)}")

            # Initial creation of 2x2 system
            create_equation_entries(2)

            # Update entries when size changes
            size_combo.bind('<<ComboboxSelected>>', 
                           lambda e: create_equation_entries(size_var.get()))

            ttk.Button(input_frame, text="Solve", 
                      command=calculate_system).pack(pady=10)

        except Exception as e:
            self.current_number = "Error"
            self.display_var.set("Error")

    def button_click(self, value):
        if value == 'Sys\nEq':
            self.solve_system()
            return
            
        if value.isdigit() or value == '.':
            if self.start_new_number:
                self.current_number = value
                self.start_new_number = False
            else:
                self.current_number += value
        elif value in ['π', 'e']:
            self.current_number = str(math.pi if value == 'π' else math.e)
        elif value == 'DEL':
            self.current_number = self.current_number[:-1] if len(self.current_number) > 1 else "0"
        elif value in ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'log', 'ln', '!', '1/x', '|x|']:
            self.current_number = self.calculate_scientific(value, self.current_number)
            self.start_new_number = True
        elif value in ['+', '-', '*', '/', '^']:
            self.previous_number = float(self.current_number)
            self.operation = value
            self.start_new_number = True
        elif value == 'C':
            self.current_number = "0"
            self.previous_number = None
            self.operation = None
            self.start_new_number = True
        elif value == '±':
            if self.current_number.startswith('-'):
                self.current_number = self.current_number[1:]
            else:
                self.current_number = '-' + self.current_number
        elif value == '%':
            self.current_number = str(float(self.current_number) / 100)
        elif value == '^2':
            try:
                result = float(self.current_number) ** 2
                self.current_number = str(result)
            except:
                self.current_number = "Error"
        elif value == '√':
            try:
                num = float(self.current_number)
                if num >= 0:
                    result = math.sqrt(num)
                    self.current_number = str(result)
                else:
                    self.current_number = "Error"
            except:
                self.current_number = "Error"
        elif value == '=':
            if self.previous_number is not None and self.operation:
                try:
                    second_number = float(self.current_number)
                    if self.operation == '+':
                        result = self.previous_number + second_number
                    elif self.operation == '-':
                        result = self.previous_number - second_number
                    elif self.operation == '*':
                        result = self.previous_number * second_number
                    elif self.operation == '/':
                        if second_number != 0:
                            result = self.previous_number / second_number
                        else:
                            result = "Error"
                    elif self.operation == '^':
                        result = self.previous_number ** second_number
                    
                    self.current_number = str(result)
                    self.previous_number = None
                    self.operation = None
                    self.start_new_number = True
                except:
                    self.current_number = "Error"
        
        self.display_var.set(self.current_number)

if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg='#f0f0f0')
    calculator = Calculator(root)
    root.mainloop()