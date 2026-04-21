import pandas as pd

# Load your data to a dataframe
df = pd.read_csv("health_data.csv")
# print(df)

print("Skyler: Hi there! How are you feeling today?😊 I am your Health Assistant, Skyler. Feel free to ask me anything concerning your health❤️‍🩹.")

while True:
    # 1. Get the user input and store it in a variable
    user_text = input("\n You: ").lower()

    #2. Check if the user wants to exit
    if user_text == "quit":
        print("Skyler: Goodbye for now👋. Have a wonderful day😊!")
        break

    #3. Create a variable that will store the details structure in the csv file
    found_answer = False

    #4. Come up with a loop that loops through the entire dataframe created before
    for index, row in df.iterrows():
        #5. Clean up the key words from the csv rows
        keywords_list = str(row['Keywords']).split(',')

        #6. Below we check every keyword in the given row (Keywords)
        for word in keywords_list:
            clean_word = word.strip().lower()

            # If the keyword is inside the user's sentence
            if clean_word in user_text:
                print("Skyler:", row["Response"])
                found_answer = True
                break # Stop looking at other key words

        if found_answer:
            break # Stop looking at other answers since we already found a match

    # If we went through the entire csv and never find a match of the keywords, we need to display a message to the user
    if not found_answer:
        print("Skyler: My apologies😓: Currently, I have not been trained on an appropriate response to such a query😔. But you can try asking another question...😁")