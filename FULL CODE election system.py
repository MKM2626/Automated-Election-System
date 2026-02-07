# Remember to run without debugging, or cannot access files
# Imports required for code to function
import os
import re
import csv
import random

# changes a specific cell in an excel file
def changeCellValue(fileName, row, column, newValue):
    with open(fileName, 'r', newline='') as csvFile:
        data = list(csv.reader(csvFile))
        data[row - 1][column - 1] = newValue

    with open(fileName, 'w', newline='') as csvFile:
        csv.writer(csvFile).writerows(data)

# Function to increase the number in a list at a given index
def increaseNum(lst, index):
    if 0 <= index < len(lst):
        lst[index] += 1

# Function to count specific character in a string
def characterCounter(inputString, character):
    return inputString.count(character)

# Function to convert a dictionary value to a string separated by commas
def dictToString(dct, position):
    return ', '.join(str(item) for item in dct[position])

# Function to capitalize the first letter of each word in a string
def capWords(input_text):
    return input_text.title()

# Function to remove and replace a specific value
def cleanList(string, split, removal, replacement):
    return [word.replace(removal, replacement).strip() for word in string.split(split)]

# Function to count the number of words in a string
def wordCount(input):
    return len(input.split())

# function to swap position in a list
def swapPositions(lst, pos1, pos2):
    lst[pos1], lst[pos2] = lst[pos2], lst[pos1]
    return lst

# Function to convert a CSV file to a dictionary, using the first column as the key starting from the second row
def csvToDict(filePath, delimiter=','):
    with open(filePath, 'r', newline='') as file:
        csvReader = csv.reader(file, delimiter=delimiter)
        next(csvReader)
        dataDict = {row[0]: row[1:] for row in csvReader}
    return dataDict

# Function to validate input using regular expression pattern
def validateInput(inputString, pattern):
    return bool(re.fullmatch(pattern, inputString))

# Function to check if a file exists
def fileExists(filePath):
    return os.path.exists(filePath)

# Function to read data from a file and store it in a dictionary
def fileToDict(fileName):
    resultDict = {}
    with open(fileName, 'r') as file:
        for index, line in enumerate(file.readlines()):
            values = line.strip().split(',')
            resultDict[index + 1] = [value.strip() for value in values]
    return resultDict

# Function to write lists to a file
def listToFile(fileName, *lists):
    with open(fileName, 'a') as file:
        for lst in lists:
            file.write(','.join(str(item) for item in lst) + '\n')

# Function to start the voting process
def start():
    # If password entered correctly, continues to count votes
    decision = input('Press enter to continue to the voting system \nor enter the password to count votes \n> ')
    if decision == '123': 
        counting()

    # Check if candidates file exists; if not, the user has to enter candidate names manually
    candidateExist = fileExists("candidates.txt")
    if not candidateExist:
        # Input the candidates' last and first name separated by commas
        while True:
            inputCandidates = input("Input the candidates' last name then first name, \nin order of how candidates will be placed from first to last, \nseparating the candidates by commas, not the names \n> ")
            candidateWordCount = wordCount(inputCandidates)
            candidateCommaCount = characterCounter(inputCandidates, ',')
            if candidateWordCount // 2 - 1 == candidateCommaCount:
                break
            print('\nIncorrect input, please try again\n')

        # Input the corresponding party of each candidate, separated by commas
        while True:
            inputParty = input("\nInput the corresponding party of the candidate \nin the order of the previous input, separating each party name by commas \n> ")
            partyCommaCount = characterCounter(inputParty, ',')
            if partyCommaCount == candidateCommaCount:
                break
            print('\nIncorrect input, please try again')

        listToFile('candidates.txt', [inputCandidates], [inputParty])

    # Input the voter's full name and format it correctly
    while True:
        voterName = input("\nWhat is your full name \n> ")  # The format the name needs to meet
        if validateInput(voterName, r'^\w+(\s\w+){1,2}$'):
            format = validateInput(voterName, r'^\w+\s\w+$')
            voterName = capWords(voterName)
            if not format:
                voterName = swapPositions(voterName.split(' '), 1, 2)
                voterName = swapPositions(voterName, 0, 1)
            else:
                voterName = swapPositions(voterName.split(' '), 0, 1)
                voterName.append('')
            break
        else:
            print('\nIncorrect input, please try again')

    # Input the voter's address and format it into the correct format as in the excel file
    while True:
        voterAddress = input("\nWhere do you live, be sure to include\n 'house number, street name, suburb, postcode' \nin this exact format \n> ")
        format = validateInput(voterAddress, r'^\d+(?:[a-zA-Z])?,\s\w+\s\w+,\s\w+(?:\s\w+)?,\s\d{4}$')  # Updated address validation pattern
        if format and 5 <= wordCount(voterAddress) <= 6 and characterCounter(voterAddress, ',') == 3:
            voterAddress = capWords(voterAddress)
            voterAddress = cleanList(voterAddress, ',', ',', '')
            break
        else:
            print("\nIncorrect input, please try again")

    # Check if the voter has voted before
    while True:
        voterPriorHistory = input("\nHave you voted before, enter as y or n \n> ")
        if voterPriorHistory.lower() in ['n', 'no']:
            print('\nDuring the voting process, you will be given a list of candidates, \nyou will then rank these candidates from most to least preferred, 1 being the most preferred. \nThe position of the number you assign will correspond with the position of the candidate. \nYou will be able to see these instructions again during the voting \nprocess if you need help ')
            break
        elif voterPriorHistory.lower() in ['y', 'yes']:
            break
        else:
            print("\nIncorrect input, please try again")

    # Puts user input into the correct format, as the format in the excel file
    voterInputKey = voterName + voterAddress

    # Reads voters from the excel file and stores it in a dictionary
    voterList = csvToDict('Sample Electoral Roll 2022.csv')

    # Makes a list of completed voters
    completedVoter = {}
    for voter in voterList:
        holdPriorHistory = []
        holdPriorHistory.append(voterList[voter][len(voterList[voter]) - 1])
        completedVoter.update({voter: holdPriorHistory})

    # Removes prior history from the list, so we can check voter input key against
    for voter in voterList:
        del voterList[voter][-1]

    # Check if the voter's key is present in the voter list
    voterListCounter = 0
    while True:
        voterListCounter += 1
        # If the voter's key is found in the voter list, it continues
        if voterList[str(voterListCounter)] == voterInputKey:
            # If the voter has already voted, don't continue
            if completedVoter[str(voterListCounter)] == ['Yes']:
                print('\nYou have already voted, please do not try again')
                start()

            # If the voter hasn't voted, continue, and add that they have voted
            else:
                # Changes the prior voting history in the excel file to yes, as they have voted
                changeCellValue('Sample Electoral Roll 2022.csv', (int(voterListCounter) + 1), 9, 'Yes')
                print('\nYou are eligible to vote')
                voting()

        # If the voter's key is not found in the voter list, they are not eligible to vote
        if voterListCounter == len(voterList):
            print('\nYou are not eligible to vote')
            start()

# Handles the voting process
def voting():
    # Reads candidate file and converts it into a dictionary
    candidates = fileToDict('candidates.txt')
    while True:
        # Asks the voter to input their vote
        vote = input('\nEnter according to the order of the candidates, from most preferred being 1, to least preferred being ' + str(len(candidates[1])) + '\n' + dictToString(candidates, 1) + '\n> ')
        voteListTest = [int(num) for num in vote.split(',') if num.strip().isdigit()]
        # Validate input of the vote, in format, range, and no repeating number
        result = validateInput(vote, r'^(\d(?:, \s*\d){%d})$' % (len(candidates[1]) - 1)) and all(1 <= num <= len(candidates[1]) for num in voteListTest) and len(set(voteListTest)) == len(voteListTest)
        if result:
            break
        print('\nIncorrect input, please try again')

    # Write the voter's vote to the vote file list
    listToFile('votes.txt', [vote])

    # Restart for the next vote
    start()

# Counts the number of votes and displays the two most preferred candidates
def counting():
    # Reads vote file and converts it into a dictionary
    votes = fileToDict('votes.txt')
    # Reads candidates and their party and converts it into a dictionary
    candidates = fileToDict('candidates.txt')

    # If two candidates left, stops the elimination process
    while len(candidates[1]) != 1:
        # List of candidate score, corresponding to the order of the candidate
        candidateScore = [0] * len(candidates[1])

        # Counts the votes of most preferred
        counter = 0
        # If gone through all votes, end
        while counter < len(votes):
            counter += 1
            # Checks if vote exists in vote dictionary
            if counter in votes:
                # Finds the candidate with the maximum score for each vote
                value = min(votes[counter])  # min used instead of max as number 1 is most preferred
                votePosition = votes[counter].index(value)
                # Adds the vote to the candidate score
                candidateScore[votePosition] += 1

        # If last two candidates have the same candidate score, a 50-50 chance is used to eliminate one of the candidates
        if len(candidates[1]) == 2 and candidateScore[0] == candidateScore[1]:
            eliminatePosition = random.choice([0, 1])
        else: 
            # Eliminate the candidate with the minimum score
            eliminateValue = min(candidateScore)
            eliminatePosition = candidateScore.index(eliminateValue)
            
        candidates[1].pop(eliminatePosition)
        candidates[2].pop(eliminatePosition)
        # Removes the candidate from the votes, so the candidate vote cannot be counted again
        for lists in votes:
            votes[lists].pop(eliminatePosition)

    # Determine the percentage of voters who voted for the candidate
    votePercentage = round(candidateScore[0] / len(votes) * 100, 1)

    # Returns the most preferred candidate
    print('The candidate who is most preferred is ' + str(candidates[1][0]) + ' of the ' + str(candidates[2][0]) + ' party, \nwho has ' + str(votePercentage) + '% of the votes')
    exit()  # Ends the program, so it does not continue on to the eligibility and voting part of the code

# Starts the beginning of the program
start()