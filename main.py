import requests
import datetime

def main(): ## Request Carbon Intensity from Carbon Intensity API (NESO)
    print("Carbon Intensity Notifier Script is starting...")
    date = getDate()
    getCarbonInfo()
    sendMessageToDiscord()

def getDate(): ## Get current date using datetime
    print("Getting Date/Time information")
    currentDate = datetime.datetime.now().strftime("%Y-%m-%d") ## Hopefully compatible with Carbon Intensity API
    print(f"Current Date: {currentDate}")
    return currentDate

def getCarbonInfo():
    ## Explanation: Total 48 thirty minute intervals in a day
    startPeriod = 1 ## Start period (i.e first 30 minute interval of the day)
    endPeriod = 48 ## End period (i.e final 30 minute interval of the day)
    print("Getting Information..")

    headers = {
        "Accept": "application/json",
    }

    for i in range(startPeriod,endPeriod):
        ## Pass into an array that stores the JSON requests
        print(i)

    ## Pass array of JSON requests into convertFromJASON (maybe 1 element at a time?)
    convertFromJSON()

def convertFromJSON():
    print("Converting from JSON to a more readable format")

def sendMessageToDiscord(): ## Temporary for now, until we can find a proper solution to send either by message etc.
    print("Message being send to discord via Webhook API")


## Start the Program
main()
