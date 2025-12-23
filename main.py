"""
===================================================================================
This tool is for professional use only, use at your own risk!
No one besides the person running this tool is responsible for
any damages or issues caused by this software!

YOU HAVE BEEN WARNED!

Author: Trent W. Schake
===================================================================================
"""
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from pathlib import Path
import threading
import subprocess
import argparse
import time
import json

# Defining global vars
ARG = argparse.ArgumentParser(description="Argument Parser for the Application")



    

def main():

    # Top list for arguments
    ARG.add_argument('-w', '--wordlist', required=True, help="Wordlist used for each dork request", type=str)
    ARG.add_argument('-d', '--delay', help="Request delay in miliseconds", type=int)
    ARG.add_argument('-e', '--exceptions', help="Adds any exceptions to the request based on information you want to prioritize or not see", type=str)
    ARG.add_argument('-W', '--web-driver', required=True, help="Selects the type of webdriver to use i.e. Firefox, Chrome")
    # Parsing Arguments
    ArgumentParser = ARG.parse_args()

    # Variables to hold the data for the arguments
    Wordlist = ArgumentParser.wordlist
    RequestDelay = ArgumentParser.delay
    DorkException = ArgumentParser.exceptions

    # Request Test
    Requests()
    
def SetUp():
    try:
        LoadDriver = webdriver.Firefox()
    except Exception as ERROR_09:
        print("There was an issue loading the Firefox Webdriver")
        return ERROR_09
def Requests():
    SetUp()
    


if __name__ == '__main__':
    try:
        main()
    except Exception as ERROR:
        print(f"There was an erreor: {ERROR}")
        # Interrupt
        time.sleep(1.5)
        exit()
