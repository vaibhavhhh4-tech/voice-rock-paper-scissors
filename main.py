import random
import pyttsx3
import speech_recognition as sr

def speak(text):
    engine = pyttsx3.init()

    print( text)
    engine.say(text)
    engine.runAndWait()
def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Adjusting for ambient noise...")
        r.adjust_for_ambient_noise(source, duration=2)

        print("Listening...")
        audio = r.listen(
            source,
            timeout=5,
            phrase_time_limit=8
        )

    command = r.recognize_google(audio)
    return command.lower()

if __name__ == "__main__":

    speak("Let's play a game")

    while True:
        try:
            choices = {
                "rock" : 1,
                "paper" : -1,
                "scissor" : 0

            }

            Ch2 = {
                1 : "rock",
                -1 : "paper",
                0 : "scissor"
            }

            computer = random.choice([-1,0,1])

            speak("give your choice")

            player = take_command()
            print("Recognized:", repr(player))

            if "rock" in player:
                player = "rock"
            elif "paper" in player:
                player = "paper"
            elif "scissor" in player or "scissors" in player:
                player = "scissor"
            else:
                speak("I didn't understand. Please say rock, paper, or scissors.")
                continue

            speak(f"you chose {player}")
            speak(f"computer chose {Ch2[computer]}")

            user = choices[player]
            if(computer == user):
                speak("It's a draw 🤝")
                speak("Thanks for playing")
                break

            else:
                if(computer == -1 and user == 1):
                    speak("You lose! 😭")
                    break

                elif(computer == -1 and user == 0):
                    speak("You win! 🎉")
                    speak("Thank you for playing")
                    break
                elif(computer== 1 and user == -1):
                    speak("you win! 🎉")
                    speak("Thank you for playing")      
                    break
                elif(computer== 1 and user == 0):
                    speak("you lose!😭")
                    speak("Thank you for playing")
                    break
                elif(computer== 0 and user==1):
                    speak("You win! 🎉")
                    speak("Thank you for playing")
                    break
                elif(computer == 0 and user == -1):
                    speak("You lose! 😭") 
                    speak("Thank you for playing")
                    break
        except sr.WaitTimeoutError:
            print("No speech detected within timeout.")

        except sr.UnknownValueError:
            print("Could not understand audio.")

        except sr.RequestError as e:
            print(f"Google Speech Recognition request failed: {e}")

        except Exception as e:
            print(f"Unexpected error: {e}")            