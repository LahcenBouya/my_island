print("""
w͎̺͜e̻̙l̡͚̟c͔͇̼o̻̪͉m̢͍͙e̼͕̞
""")
choice=input("""
  welcome to my island!
  there are two doors in front of you.🚪 a red door  
  🚪 a blue door.
  which door do you want to open?
  """) 
if choice.lower()=="red":
  print('Great! now you entered the room')
  the_box=input("""
  you found three boxes:🎁 white, 🎁 black,🎁 green.
  which box do you want to open?
  """)
  if the_box.lower()=="white":
    print("""
    oops! you opened a box filled with snakes 🐍 🐍 🐍 
    """)
  elif the_box.lower()=="black":
    print("""
    oops! you opened a box filled whit spiders 🕷️ 🕷️ 🕷️
    """)
  elif the_box.lower()=="green":
    print("""
    congratulations! you found the treasure! 💰 💰 💰
    """)
  else:
    print('invalide choice 🙅 🙅 🙅')
elif choice.lower()=="blue":
  print("""
  oops! you choose the crocodile door.
  game over! 🐊 🐊 🐊
  """)
else:
  print('invalide choice 🙅 🙅 🙅')
