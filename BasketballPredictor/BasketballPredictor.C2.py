#BasketballPredictor.C2.py


"""
MAT-160/Computer Science I - Sarah Harley - Fall 2026 - Honors Program
This program will take the, user given, stats from the regular season of two 
teams and then try to accurately pick which team will win during March Madness.
Stats used: 
Win Percentage 
Avg. Points per Game 
Field-goal Percentage 
Three-point Percentage
Avg. Rebounds
Turnover Percentage
Tournament Seat
Free throw percentage

This version of the program will use the equation; 100sin^2((pi*x)/100) or 100((sin((pi*x)/100))*(sin((pi*x)/100)))
to tally points. I'll use it's antiderivative, 50x - (2500/pi)sin((pi*x)/50) 
to assign points based on the area under the bellcurve.
This version takes the inserted stat, subtracts the lowest stat in the league, divides by the range
from the highest to the lowest stat, and then multiplies by 100 before putting 
it into the point equation. This makes the lowest stat value at  0 and the 
highest at 100 before putting it into the point eauation.
"""

import math


def win_calc(berlin):      #Calculates points given from win percentage
    lowest_in_the_league1 = .094
    highest_in_the_league1 = 1.0
    points1 = berlin - lowest_in_the_league1
    points1 = points1 / (highest_in_the_league1 - lowest_in_the_league1)
    points1 = points1 * 100
    points_from_wining = (50 * (points1)) - ((2500 / math.pi) * math.sin((math.pi * points1) / 50))
    points_from_wining *= 1.0
    return points_from_wining

def ppg_calc(dublin):      #Calculates points given from points per game
    lowest_in_the_league2 = 61.53
    highest_in_the_league2 = 91.2
    points2 = dublin - lowest_in_the_league2
    points2 = points2 / (highest_in_the_league2 - lowest_in_the_league2)
    points2 = points2 * 100
    points_from_points = (50 * (points2)) - ((2500 / math.pi) * math.sin((math.pi * points2) / 50))
    points_from_points *= 1.0
    return points_from_points

def fgp_calc(london):      #Calculates points given from field goal percentage
    lowest_in_the_league3 = .398
    highest_in_the_league3 =.521
    points3 = london - lowest_in_the_league3
    points3 = points3 / (highest_in_the_league3 - lowest_in_the_league3)
    points3 = points3 * 100
    points_from_scoring = (50 * (points3)) - ((2500 / math.pi) * math.sin((math.pi * points3) / 50))
    points_from_scoring *= 1.0
    return points_from_scoring

def tpp_calc(bogotá):      #Calculates points given from three point percentage
    lowest_in_the_league4 = .3
    highest_in_the_league4 = .403
    points4 = bogotá - lowest_in_the_league4
    points4 = points4 - (highest_in_the_league4 - lowest_in_the_league4)
    points4 = points4 * 100
    points_from_three = (50 * (points4)) - ((2500 / math.pi) * math.sin((math.pi * points4) / 50))
    points_from_three *= 1.0
    return points_from_three

def rebound_calc(moscow):      #Calculates points given from rebounds
    lowest_in_the_league5 = 29.1
    highest_in_the_league5 = 45.1
    points5 = moscow - lowest_in_the_league5
    points5 = points5 / (highest_in_the_league5 - lowest_in_the_league5)
    points5 = points5 * 100
    points_from_rebounds = (50 * (points5)) - ((2500 / math.pi) * math.sin((math.pi * points5) / 50))
    points_from_rebounds *= 1.0
    return points_from_rebounds

def turnover_calc(washington):      #Calculates points given from turnover percentage
    lowest_in_the_league6 = .102
    highest_in_the_league6 = .194
    points6 = 1 - washington
    points6 = points6 - (1 - highest_in_the_league6)
    points6 = points6 / (highest_in_the_league6 - lowest_in_the_league6)
    points6 = points6 * 100
    points_from_turnover = (50 * (points6)) - ((2500 / math.pi) * math.sin((math.pi * points6) / 50))
    points_from_turnover *= 1.0
    return points_from_turnover

def seat_calc(paris):      #Calculates points given from a team's tournament seat 
    points7 = paris / 64 * 100
    points_from_seat = (50 * (points7)) - ((2500 / math.pi) * math.sin((math.pi * points7) / 50))
    points_from_seat *= 1.0
    return points_from_seat

def ftp_calc(tokyo):      #Calculates points given from free throw percentage   
    lowest_in_the_league7 = .641
    highest_in_the_league7 = .799
    points8 = tokyo - lowest_in_the_league7
    points8 = points8 / (highest_in_the_league7 - lowest_in_the_league7)
    points8 = points8 * 100
    points8 = points8 * 100
    points_from_free = (50 * (points8)) - ((2500 / math.pi) * math.sin((math.pi * points8) / 50))
    points_from_free *= 1.0
    return points_from_free
    
#ending in _avg indicates the value is an averge
#ending in _p indicates it is a percentage

print("Hello, welcome to The Basketball Predictor, Version C2!\n")

print("Now it is time to enter your teams! (ex. Chicago Bulls)")
team1 = input("Enter the name of team 1: ")
team2 = input("Enter the name of team 2: ")

print(f"\nNow for The {team1}!\n")

team1_win_p = float(input(f"Please input the win percentage of The {team1} this season as a decimal: "))
team1_point_avg = float(input(f"Please input the average points per game of The {team1} this season: "))
team1_fieldg_p = float(input(f"Please input the field goal percentage of The {team1} this season as a decimal: "))
team1_threep_p = float(input(f"Please input the three point percentage of The {team1} this season as a decimal: "))
team1_rebound_avg = float(input(f"Please input the average rebounds per game of The {team1} this season: "))
team1_turnover_p = float(input(f"Please input the turnover percentage The {team1} this season as a decimal: "))
team1_seat = int(input(f"Please enter the overall seat of The {team1} (Not the regional): "))
team1_free_tp = float(input(f"Please input the free throw percentage of The {team1} this season as a decimal: "))

team1_total_points = win_calc(team1_win_p) + ppg_calc(team1_point_avg) + fgp_calc(team1_fieldg_p) + tpp_calc(team1_threep_p) + rebound_calc(team1_rebound_avg) + turnover_calc(team1_turnover_p) + seat_calc(team1_seat) + ftp_calc(team1_free_tp)

print(f"\nNow for The {team2}!\n")

team2_win_p = float(input(f"Please input the win percentage of The {team2} this season as a decimal: "))
team2_point_avg = float(input(f"Please input the average points per game of The {team2} this season: "))
team2_fieldg_p = float(input(f"Please input the field goal percentage of The {team2} this season as a decimal: "))
team2_threep_p = float(input(f"Please input the three point percentage of The {team2} this season as a decimal: "))
team2_rebound_avg = float(input(f"Please input the average rebounds per game of The {team2} this season: "))
team2_turnover_avg = float(input(f"Please input the turnover percentage of The {team2} this season as a decimal: "))
team2_seat = int(input(f"Please enter the seat of The {team2} (Not the regional): "))
team2_free_tp = float(input(f"Please input the free throw percentage of The {team2} this season as a decimal: "))

team2_total_points = win_calc(team2_win_p) + ppg_calc(team2_point_avg) + fgp_calc(team2_fieldg_p) + tpp_calc(team2_threep_p) + rebound_calc(team2_rebound_avg) + turnover_calc(team2_turnover_avg) + seat_calc(team2_seat) + ftp_calc(team2_free_tp)

if team1_total_points > team2_total_points:
    print(f"\nThe {team1} are predicted to win the game!")

if team2_total_points > team1_total_points:
    print(f"\nThe {team2} are predicted to win the game!")
    
if team1_total_points == team2_total_points:
    if team1_seat < team2_seat:
        print(f"\nThe {team1} are predicted to win the game!")
    if team2_seat < team1_seat:
        print(f"\nThe {team2} are predicted to win the game!")

