import requests
import datetime

def main(): ## Request Carbon Intensity from Carbon Intensity API (NESO)
    print("Carbon Intensity Notifier Script is starting...")

    ## Get Dates
    print("Getting Date/Time information")
    today = datetime.date.today()
    print(f"Current Date: {today}")
    tomorrow = datetime.date.today() + datetime.timedelta(days=1)
    print(f"Tomorrow Date: {tomorrow}")

    ## Get Carbon Info
    todaysCarbonInfo = getCarbonInfo(today)
    tomorrowCarbonInfo = getCarbonInfo(tomorrow) ## Remove function for this as can be done in one line
    sendMessageToDiscord()


def getCarbonInfo(currentDate):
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
