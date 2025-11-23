class user:
    def __init__(self,name):
        self.name=name
    
    def __str__(self):
        return self.name

class message:
    def __init__(self,sender,receiver,txt):
        self.sender=sender
        self.reciever=receiver
        self.txt=txt
    
    def __str__(self):
        return f"{self.sender}-> {self.reciever} said {self.txt}"


class chatroom:
    def __init__(self):
        self.person=[]
        self.messages=[]
    
    def add_user(self,new):
        self.person.append(new)
        print(f"added user: {new}")
    
    def remove_user(self,new):
        if new in self.person:
            self.person.remove(new)
        print(f"left user : {new}")

    
    def send_message(self,sender,reciver,txt):
        if sender not in self.person:
            print("not in chatroom")
            return
        
        if reciver not in self.person:
            print("not in chatroom")
            return
        
        msg=message(sender,reciver,txt)
        self.messages.append(msg)
        print(f"message sent: {msg}")
    
    def chat_history(self):
        print("--------chat history--------")
        for msg in self.messages:
            print(msg)
        print("---------end history----------")
        
    
u1=user("rani")
u2=user("mina")
u3=user("radha")

room=chatroom()

room.add_user(u1)
room.add_user(u2)

room.send_message(u1,u2,"hi mina , i am rani")
room.send_message(u2,u1,"hi how are you?")
room.send_message(u1,u2,"i am good")

room.add_user(u3)
room.send_message(u3,u1,"hi am new to this group......")

room.chat_history()

room.remove_user(u2)


