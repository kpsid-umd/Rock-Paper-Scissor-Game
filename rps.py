"""A template for a python script deliverable for INST326.
Challenges Encountered: ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Partner name: Abel Tilahun 
"""

import sys
import argparse
import os

def determine_winner(p1, p2):
    """Determines the winner of the rock, paper, and scissors round based on the hand shapes chosen by player 1 and player 2. 
     
    Args:
        p1(str): the hand shape that player 1 chose from, either r, p, or s.
        p2(str): the hand shape that player 2 chose from, either r, p, or s.
   
    Returns:
        str: the winner of the round, either player1, player2 or tie.
    """

    if p1 == p2:
        return "tie"  #If both players choose the same option, it will be a tie.
    elif p1 == "p" and p2 == "r":
        return "player1" #returns player1 as the winner if p1 chooses paper and if p2 chooses rock
    elif p1 == "r" and p2 == "s":
        return "player1" # returns player1 as the winner if p1 chooses rock and if p2 chooses scissors
    elif p1 == "s" and p2 == "p":
        return "player1" # returns player1 as the winner if p1 chooses scissors and if p2 chooses paper
    else:
        return "player2" # if none of the conditions for player1 to win are met, then player2 is the winner.


def main(player1_name, player2_name):
    """ Plays one round of rock, paper and scissors between player1 and player2. It also takes the names of the players.

    Args:
        player1_name (str): name of player1
        player2_name (str): name of player2

    Side effects:
        Asks the player's their hand shape choice and prints the winner of the round.
    """
    player1_option = input("Enter player1's hand shape ('r', 'p', or 's'): ") 
    os.system('cls||clear') # Clears the screen
    player2_option = input("Enter player2's hand shape ('r', 'p', or 's'): ")
    
    winner_of_round = determine_winner(player1_option, player2_option) # This calls the determine_winner function to see which player won the round.

    if winner_of_round == "tie":
        print("Tie!") # if both players choose the same option, it is a tie.
    elif winner_of_round == "player1":
        print(player1_name + " wins!") # if player1 wins, it prints player1's name 
    else:
        print(player2_name + " wins! ") # if player2 wins, it prints player2's name
         


def parse_args(args_list):
    """Takes a list of strings from the command prompt and passes them through as
    arguments
    Args:
    args_list (list) : the list of strings from the command prompt
    Returns:
    args (ArgumentParser)
    """
    #For the sake of readability it is important to insert comments all throughout.
    #Complicated operations get a few lines of comments before the operations commence.
    #Non-obvious ones get comments at the end of the line.
    #For example:
    #This function uses the argparse module in order to parse command line arguments.
    
    parser = argparse.ArgumentParser() #Create an ArgumentParser object.
    
    #Then we will add arguments to this parser object.
    #In this case, we have a required positional argument.
    #Followed by an optional keyword argument which contains a default value.
    
    parser.add_argument('p1_name', type=str, help="Please enter Player1's Name")
    parser.add_argument('p2_name', type=str, help="Please enter Player2's Name")
    
    args = parser.parse_args(args_list) #We need to parse the list of command line arguments using this object.
    
    return args

if __name__ == "__main__":
    
    #If name == main statements are statements that basically ask:
    #Is the current script being run natively or as a module?

    #It the script is being run as a module, the block of code under this will not beexecuted.
    #If the script is being run natively, the block of code below this will be executed.

    arguments = parse_args(sys.argv[1:]) #Pass in the list of command line arguments to the parse_args function.
    
    #The returned object is an object with those command line arguments as attributes of an object.
    #We will pass both of these arguments into the main function.
    #Note that you do not need a main function, but you might find it helpfull.
    #You do want to make sure to have minimal code under the 'if __name__ == "__main__":' statement.

    main(arguments.p1_name, arguments.p2_name)