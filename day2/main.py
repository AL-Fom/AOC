from pathlib import Path 

filepath = Path(__file__).parent / "AOC_Day2.txt"

destinations = ()
waypoints = ['r','o','y','g','b','v']

with open(filepath) as colorinput:
    destinations = colorinput.read()
    
destination_list = [ch for ch in destinations]  

def find_location(dest, wp):
    pointer = 0
    step = 0
    for i in range(0,len(dest)):
        if wp[pointer]==dest[i]:
            pointer+=1
            if pointer==len(wp):
                    pointer=pointer%len(wp)
            step+=1
        while wp[pointer]!=dest[i]:
            pointer+=1
            step+=1
            if pointer==len(wp):
                pointer=pointer%len(wp)
    
    return step

print (f'the final code is {find_location(destinations,waypoints)}')
        
        
#TASK 2

order = ['r', 'v', 'b', 'g', 'y', 'o']
order_dict = {value: index for index, value in enumerate(order)}
sorted_list = sorted(destination_list, key=lambda x: order_dict[x])

print(f"the longest code is {find_location(sorted_list,waypoints)}")

