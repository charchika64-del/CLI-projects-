import requests
import time
import random
url = "https://lrclib.net/api/search"#returns a list 

#ANSI colours
red="\033[31m"
green="\033[32m"
sky_blue="\033[38;5;117m"
blue="\033[34m"
yellow="\033[33m"
pink="\033[38;5;205m"
reset="\033[0m"
colours = [red,green,sky_blue,blue,yellow,pink]

def sing(lyrics):
    custom_colour = random.choice(colours)
    for words in lyrics:          
          time.sleep(0.07) #prints each sing after 0.05 sec
          print(f"{custom_colour}{words}{reset}",flush=True,end="") #colours it  
             
print("Welcome to lyrics fetcher") 
print("Type 'q' to quit.")
while True:
    song = input("\nEnter song_")
    params = {"q": song}
    if song.lower().strip()=="q":
        break
    try:
        songs = requests.get(url,params=params,timeout=5)
        songs = songs.json()
        if len(songs)==1:
            lyrics = songs[0]["plainLyrics"] 
            sing(lyrics)
        elif len(songs)>1:
            print("There are multiple results-")
            for index,matched_song in enumerate(songs):
                print(index+1,matched_song["trackName"],matched_song["artistName"],matched_song["albumName"])                
            song_num = int(input("Enter your song number_"))
            lyrics = songs[song_num-1]["plainLyrics"]
            sing(lyrics)
        else:#if len is 0 or list is empty
            print("No matches found")
    except IndexError:
         print("Song not found")
    except requests.exceptions.Timeout:
        print("The request is taking time.")
    except ValueError:
        print("Type a number")

    
