import time
import random

#---Sample sentence---
sen_1 = "ChatGPT is a free app that lets you create and transform images, have conversations, and get advice from OpenAI's latest models. You can also upload photos, find creative ideas, and access instant answers with ChatGPT."
sen_2 = "Chat, learn, write, translate, search, and engage – All for free! Hello, I'm ChatGBT, an AI-powered chatbot. Ask me anything! Note: AI models can sometimes generate incorrect or misleading information. It is essential to double-check any information provided by these models with reliable sources to ensure accuracy and reliability."
sen_3 = "Nov 30, 2022 · We’ve trained a model called ChatGPT which interacts in a conversational way. The dialogue format makes it possible for ChatGPT to answer followup questions, admit its mistakes, challenge incorrect premises, and reject inappropriate requests."
sen_4 = "ChatGPT is sensitive to tweaks to the input phrasing or attempting the same prompt multiple times. For example, given one phrasing of a question, the model can claim to not know the answer, but given a slight rephrase, can answer correctly."
sen_5 = "Dive into a hobby. Answer complex questions. With ChatGPT, you can type or start a real-time voice conversation by tapping the soundwave icon in the mobile app. Click the web search icon to get fast, timely answers with links to relevant web sources. With canvas, you can work with ChatGPT on projects that require editing and revisions."
sen_6 = "Artificial intelligence (AI) is the capability of computational systems to perform tasks typically associated with human intelligence, such as learning, reasoning, problem-solving, perception, and decision-making."
sen_7 = "The concept of AGI is closely associated with the concept of the technological singularity -- a future wherein an artificial superintelligence far surpasses human cognitive abilities, potentially reshaping our reality in ways beyond our comprehension."
sen_8 = "Directly underneath AI, we have machine learning, which involves creating models by training an algorithm to make predictions or decisions based on data. It encompasses a broad range of techniques that enable computers to learn from and make inferences based on data without being explicitly programmed for specific tasks."
sen_9 = "The general problem of simulating (or creating) intelligence has been broken into subproblems. These consist of particular traits or capabilities that researchers expect an intelligent system to display. The traits described below have received the most attention and cover the scope of AI research."
sen_10 = "Artificial intelligence (AI) is the theory and development of computer systems capable of performing tasks that historically required human intelligence, such as recognizing speech, making decisions, and identifying patterns. AI is an umbrella term that encompasses a wide variety of technologies, including machine learning and deep learning. "

#---Get a random sentence---
sentance=random.randint(1,10)
print("----- Typing Speed Tester -----")
if sentance==1:
    a=sen_1
elif sentance==2:
    a=sen_2
elif sentance==3:
    a=sen_3
elif sentance==4:
    a=sen_4
elif sentance==5:
    a=sen_5
elif sentance==6:
    a=sen_6
elif sentance==7:
    a=sen_7
elif sentance==8:
    a=sen_8
elif sentance==9:
    a=sen_9
elif sentance==10:
    a=sen_10
print("\nType the following sentence:\n")
print(a)
#---Ask user to start the test---
print("\nPress Enter when ready...")

input()

#---Start time---
start_time = time.time()

#---User input---
typed_text = input("\nStart typing: ")

#---End time---
end_time = time.time()

#---Time taken---
time_taken = end_time - start_time

#---Word count---
words = len(a.split())

#---Typing speed---
wpm = (words / time_taken) * 60

#---Calculate the accuracy---
correct_chars = 0
for i in range(min(len(a), len(typed_text))):
    if a[i] == typed_text[i]:
        correct_chars += 1

accuracy = (correct_chars / len(a)) * 100

#---Result---
print("\n----- Results -----")
print(f"Time Taken : {round(time_taken, 2)} seconds")
print(f"Typing Speed : {round(wpm, 2)} WPM")
print(f"Accuracy : {round(accuracy, 2)} %")  







































