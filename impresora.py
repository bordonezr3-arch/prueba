import tkinter as tk
from tkinter import messagebox

# ---------------- QUEUE ----------------

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

# ---------------- PRINT TASK ----------------

class PrintTask:
    def __init__(self, task_id, pages, arrival_time):
        self.task_id = task_id
        self.pages = pages
        self.arrival_time = arrival_time

# ---------------- PRINTER ----------------

class Printer:
    def __init__(self, speed):
        self.speed = speed
        self.current_task = None
        self.time_remaining = 0

    def busy(self):
        return self.current_task is not None

    def start_next(self, task):
        self.current_task = task
        self.time_remaining = task.pages * self.speed

    def tick(self):
        if self.current_task:
            self.time_remaining -= 1

            if self.time_remaining <= 0:
                self.current_task = None

# ---------------- VARIABLES ----------------

queue = Queue()
printer = Printer(1)

task_id = 1
current_time = 0

wait_times = []
max_queue = 0
max_wait = 0
max_wait_task = ""

# ---------------- FUNCIONES ----------------

def agregar_trabajo():
    global task_id

    try:
        pages = int(entry_pages.get())

        if pages <= 0:
            messagebox.showerror("Error", "Ingrese un número válido")
            return

        task = PrintTask(task_id, pages, current_time)

        queue.enqueue(task)

        lista.insert(
            tk.END,
            f"Trabajo {task_id} - {pages} páginas"
        )

        task_id += 1

        entry_pages.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Solo números")

def simular():
    global current_time
    global max_queue
    global max_wait
    global max_wait_task

    if queue.is_empty():
        messagebox.showinfo("Info", "No hay trabajos")
        return

    procesados = 0

    while not queue.is_empty() or printer.busy():

        if queue.size() > max_queue:
            max_queue = queue.size()

        if not printer.busy() and not queue.is_empty():

            task = queue.dequeue()

            espera = current_time - task.arrival_time

            wait_times.append(espera)

            if espera > max_wait:
                max_wait = espera
                max_wait_task = task.task_id

            printer.start_next(task)

            procesados += 1

        printer.tick()

        current_time += 1

    promedio = sum(wait_times) / len(wait_times)

    resultado.config(
        text=
        f"Trabajos procesados: {procesados}\n\n"
        f"Tiempo promedio de espera: {promedio:.2f}\n\n"
        f"Mayor espera: Trabajo {max_wait_task} ({max_wait})\n\n"
        f"Tamaño máximo de cola: {max_queue}"
    )

# ---------------- INTERFAZ ----------------

ventana = tk.Tk()
ventana.title("Cola de Impresión")
ventana.geometry("500x500")

titulo = tk.Label(
    ventana,
    text="SIMULACIÓN DE IMPRESORA",
    font=("Arial", 16)
)
titulo.pack(pady=10)

label = tk.Label(
    ventana,
    text="Cantidad de páginas:"
)
label.pack()

entry_pages = tk.Entry(ventana)
entry_pages.pack(pady=5)

btn_agregar = tk.Button(
    ventana,
    text="Agregar Trabajo",
    command=agregar_trabajo
)
btn_agregar.pack(pady=5)

btn_simular = tk.Button(
    ventana,
    text="Iniciar Simulación",
    command=simular
)
btn_simular.pack(pady=5)

lista = tk.Listbox(
    ventana,
    width=50,
    height=10
)
lista.pack(pady=10)

resultado = tk.Label(
    ventana,
    text="",
    justify="left",
    font=("Arial", 11)
)
resultado.pack(pady=20)

ventana.mainloop()