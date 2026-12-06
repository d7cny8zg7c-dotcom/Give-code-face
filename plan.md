START
    PROMPT user for "Enter the student's score (0-100): "
    READ input and CONVERT to decimal number (FLOAT) as score

   IF score < 0 OR score > 100 THEN
        OUTPUT "Error: scores must be between 0 and 100."
    ELSE
        SET points_to_full = 100 - score

  IF score >= 80 THEN
      OUTPUT "Grade:A"
      ELSE IF score >= 70 THEN
      OUTPUT "Grade:B"
      ELSE IF score >= 60 THEN
      OUTPUT "Grade:C"
      ELSE IF score >= 50 THEN
      OUTPUT "Grade:D"
      ELSE IF score >= 40 THEN
      OUTPUT "Grade:E"
      ELSE IF score >= 30 THEN
      OUTPUT "Grade:F"
      ELSE
      OUTPUT "Grade:U"
      END IF

  IF score <= 100 AND NOT (score < 50) THEN
            OUTPUT "You passed!"
        ELSE
            OUTPUT "You need to retake this quiz!"
        END IF

  OUTPUT "Points needed for 100:", ROUND(points_to_full, 2)
    END IF
END
