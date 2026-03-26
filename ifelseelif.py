music_genre = ("pop","rock","classical","jazz")
mood = ("energetic","relaxing","though-provoking")

select_music = input("whats your music genre : ").lower()
select_mood = input("whats your mood now : ").lower()
if select_music=="pop" and select_mood=="energetic":    
    print("recomended : upbeat dance playlist")    
elif select_music == "rock" or select_mood == "energetic" :     
    print("recomended : high energy rock anthems")    
elif select_music == "classical" and select_mood == "relaxing":    
    print("recomended : calming orchestral pieces")    
else:    
    print("recomended : explore something new, perhaps a chill rlectronic mix")

