import requests
import datetime

def main(): ## Request Carbon Intensity from Carbon Intensity API (NESO)
    print("Carbon Intensity Notifier Script is starting...")

    getDate()
    getCarbonInfo()
    convertFromJSON()
    sendMessageToDiscord()

def getDate():
    print("Getting Date/Time information")

def getCarbonInfo():
    print("Getting Information..")

def convertFromJSON():
    print("Converting from JSON to a more readable format")

def sendMessageToDiscord(): ## Temporary for now, until we can find a proper solution to send either by message etc.
    print("Message being send to discord via Webhook API")


## Start the Program
main()
