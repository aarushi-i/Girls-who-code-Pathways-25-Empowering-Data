#Breach Bot Starter Code
BreachYear = 2017

#Greets user
print("Hello! I'm BreachBot.")
userName = input("What is your name?\n")
print("Nice to meet you " + userName)

#Recounts year of Breach
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - BreachYear
print(f"That means it has been {timePassed} years since the National Health Services data breach")



#Introduces Breach

print("Would you like to learn about the National Health Services data breach?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains Breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, or (c) I would like to hear your reflection")
  topic = input()
  
  if topic.lower() == "a":
    print("In 2017 many UK hospitals were hit with a ransomeware attack. It focussed on encrypting medical files and freezing systems. The same attack also hit many other countries as well and is thought to have used an exploit published in a prior breach.")
  
  elif topic.lower() == "b":
    print("The organisations affected claim no data was lost and some hospitals cancelled non-essential services.")
  
  elif topic.lower() == "c":
    break
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
  
  input("Press enter to continue\n")

#Introduces my take

print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a)relation to CIA triad, (b) my reaction, (c) my advice or (d) none")
  topic = input()

  if topic.lower() == "a":
    print("This relates of the availability pillar. The hospitals weren’t able to access data because it was locked behind ransomware.")

  elif topic.lower() == "b":
    print("I agree with the organization's response because it is incredibly difficult to fight against ransomware attacks so there wasn’t much they could have done. No decryption key was publically available either and $300 is a relatively small amount")

  elif topic.lower() == "c":
    print("I would convince victims to take action by telling them about the dangers of a data breach: loss of privacy, identity theft ect. My advice would be to contact authorities and make sure none of their data was on the web.")
    
  elif topic.lower() == "d":
    break
    
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")

  input("Press enter to continue\n")

#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")