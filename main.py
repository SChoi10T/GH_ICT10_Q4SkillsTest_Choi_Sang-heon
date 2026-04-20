# SKILLS TEST
from pyscript import display, document # pyright: ignore[reportMissingImports]
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR) # Preload to avoid font cache message during user action
import matplotlib.pyplot as plt


plt.figure()
plt.plot([0, 1], [0, 1])
plt.close()

months = np.array(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
absences = np.array([0, 0, 0, 0, 0, 0, 0, 0, 0, 0])

def attendance_graph(e):
    months_index = int(document.getElementById('AttendanceDropdown').value)
    absences_num = int(document.getElementById('input2').value)

    absences[months_index] += absences_num

    # Figure Design
    fig, ax = plt.subplots()
    ax.plot(months, absences, marker='o', color='blue')
    
    ax.set_title("Attendance Tracker")
    ax.set_xlabel('Months')
    ax.set_ylabel('Absences')
    ax.grid(linestyle='-', alpha=0.5)

    # We clear the output div first to replace the old graph
    output = document.getElementById('output')
    output.innerHTML = "" 
    display(fig, target="output")
