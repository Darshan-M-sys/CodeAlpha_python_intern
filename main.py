# simple Chatbot with predefine Replays

def simpleChatBot():
  count=0
  maxChat=20
  #limit chat only 20 chat is possible  
  while count<maxChat:
    count+=1
    userInput=input("you:").lower() # taking user input in lower case 
    if userInput=="hi":
      print("Chatbot:Hello!.")
    elif userInput=="hello":
      print("Chatbot:Hi'There!")
    elif userInput=="how are you":
      print("Chatbot: I'm fine, thanks.")
    elif userInput=="what is your name":
      print("Chatbot: I'm your virtual assistant.")
    elif userInput=="good morning":
      print("Chatbot : Very good morning , today how may I help you .")
    elif userInput=="good evening":
      print("Chatbot : Very good evening , today how may I help you.")
    elif userInput=="how was the day":
      print("Chatbot :It's going good thanks")
    elif userInput=="what is python":
      print("Chatbot : Python is a high level and interpreter programming Language used to create web apps , AI models , Games  and even me also builded using python.")
    elif userInput =="bye":
      print("Chatbot:Good bye!.")
      #last chat when the user enter the bye then the chat is exit 
      break
    else:
      # when the yours enter the wrong or not predefine replays i shows message
      print("Chatbot: Sorry I did'nt understand.")
  #if the chat is cross the limit  automatically break the loop 
  print("🔚Your Chat is expire please reset")
  
      
simpleChatBot()