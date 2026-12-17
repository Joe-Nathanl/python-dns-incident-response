# code to display the devices in the lab 

import csv


with open("network_devices.csv", "r") as file:
    reader = csv.DictReader(file)


    for device in reader:
        print(device["Device Name"])


