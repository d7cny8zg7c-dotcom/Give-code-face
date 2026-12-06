# Get the user's score and convert to float for decimal scores
score = float(input("Enter the student's score (0-100): "))

# Check for invalid input first so out-of-range scores are not graded
if score < 0 or score > 100:
  print("Error: scores must be between 0 and 100.")
else:
  # Calculate points remaining to reach 100 and store in a clear variable
  points_to_full = 100 - score

  # Chained conditional and stops at first match
  if score >= 80:
    print("Grade:A")
  elif score >= 70:
    print("Grade:B")
  elif score >= 60:
    print("Grade:C")
  elif score >= 50:
    print("Grade:D")
  elif score >= 40:
    print("Grade:E")
  elif score >= 30:
    print("Grade:F")
  else:
    print("Grade:U")

  # Second decision: check whether the student passed using and and not
  # 'not (score < 50)' explicitly checks that the score is not below the 50 pass mark
  if score <= 100 and not (score < 50):
    print("You passed!")
  else:
    print("You need to retake this quiz!")

  # Show how many points were missed out of 100
  print("Points needed for 100:", round(points_to_full, 2))
