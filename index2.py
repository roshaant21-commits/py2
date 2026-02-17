# Start
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# End
from graphlib import Digraph

flowchart = Digraph(format="png")
flowchart.attr(rankdir="TB")

flowchart.node("A", "Start")
flowchart.node("B", "Input Number")
flowchart.node("C", "Number % 2 == 0?")
flowchart.node("D", "Print Even")
flowchart.node("E", "Print Odd")
flowchart.node("F", "End")

flowchart.edge("A", "B")
flowchart.edge("B", "C")
flowchart.edge("C", "D", label="Yes")
flowchart.edge("C", "E", label="No")
flowchart.edge("D", "F")
flowchart.edge("E", "F")

flowchart
