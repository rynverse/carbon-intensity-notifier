import requests
import datetime

def main(): ## Request Carbon Intensity from Carbon Intensity API (NESO)
    print("Carbon Intensity Notifier Script is starting...")
    date = getDate()
    futureDate = getFutureDate()
    getCarbonInfo(date)
    sendMessageToDiscord()

def getDate(): ## Get current date using datetime
    print("Getting Date/Time information")
    currentDate = datetime.datetime.now().strftime("%Y-%m-%d") ## Hopefully compatible with Carbon Intensity API
    print(f"Current Date: {currentDate}")
    return currentDate

def getFutureDate():
    print("Getting Future Date..")

def getCarbonInfo(currentDate,futureDate):
    ## Explanation: Total 48 thirty minute intervals in a day
    startPeriod = 1 ## Start period (i.e first 30 minute interval of the day)
    endPeriod = 48 ## End period (i.e final 30 minute interval of the day)
    jsonResponses = ['null'] * 48
    print("Getting Information..")

    headers = {
        "Accept": "application/json",
    }

    for i in range(startPeriod,endPeriod):
        ## Gets Carbon Intensity for Current Day in half hour intervals
        jsonResponses[i] = requests.get('https://api.carbonintensity.org.uk/intensity/date/'+str(currentDate)+'/'+str(i))
        ## Debugging Purposes
        print(i)
        print(jsonResponses[i].json())

    ## Pass array of JSON requests into convertFromJSON (maybe 1 element at a time?)
    convertFromJSON(jsonResponses)

def convertFromJSON(jsonResponses):
    print("Converting from JSON to a more readable format")

def sendMessageToDiscord(): ## Temporary for now, until we can find a proper solution to send either by message etc.
    print("Message being send to discord via Webhook API")


## Start the Program
main()
