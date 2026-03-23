from google.genai  import Client

class nlpModel:

    def get_model(self,user_text):

        GOOGLE_API_KEY ="AIzaSyDxDbi4_Awsc5WOkNc1FA9G93IYM0htjLU"
        try:

                client =Client(api_key=GOOGLE_API_KEY)
                response = client.models.generate_content(
                    model="gemini-2.5-flash", 
                    contents=user_text)   
                return response.text
        except Exception as e:
            print(e)

            
    

class NlpApp(nlpModel):
     def __init__(self):
         self.__database={}
         self.first_menu()

     def first_menu(self):
         first_input= input("""
Hi how would you like to proceed ?
    1. Not a member ? Rejister
    2. Already a memeber ? Login 
    3. Happy day Exit 

""")
         if first_input=="1":
             self.__rejister()

         

         elif first_input=="2":
             self.__login()

         
         else:
             exit()
     def second_menu(self):
         second_input=input("""
 Hi  how would you like to proceed ?
    1. sentiment Analysis
    2. Langauge translation 
    3. Language Detection
                            


""")
         if second_input=="1":
             self.__sentiment_analysis()
         elif second_input=="2":
             self.__language_translation()
         elif second_input=="3":
             self.__language_detection()



     def __rejister(self):
         name=input("Enter your name:")
         email=input("Enter your email :")
         password=input("Enter your password:")

         if email in self.__database:
             print("Your email is already exist ")
        
         else :
             self.__database[email]=[name,password]
             print(" Rejistation succesfulyy , Now you can loggin !")
             print(self.__database)
             
             self.second_menu()

     def __login(self)  :
         email=input("Enter your email :")
         password=input("Enter your password: ")
         if email in self.__database:
             if self.__database[email][1]==password:
                 print("Login Successfull")
                 self.second_menu()
             else:
                 print("Incorrect Password !")
                 self.first_menu()
         else :  
            print("Email not found . please rejister first  ")
            self.first_menu()
     

     def __sentiment_analysis(self):
         user_text=input("Enter your text :")
         model=super().get_model(f'Give the sentiment of this sentence: "{user_text}"')

         print("Sentiment Analysis results ")
         print(model)
         self.second_menu()
     def __language_translation(self):
          language=input("Enter your translate language :")
          user_text=input("Enter your text :")
        

          model=super().get_model(f"Translate this sentence to {language}: {user_text}")
          print(f"Translation Results !")
          print(model)
          self.second_menu()

     def __language_detection(self):
         user_text=input("Enter your text :")
         model=super().get_model(f"Detect the language of this sentence :{user_text} ")
         print("Laguage Detection Results !") 
         print(model)
         self.second_menu()


    
         
         
             
              

             
         

nlp=NlpApp()





