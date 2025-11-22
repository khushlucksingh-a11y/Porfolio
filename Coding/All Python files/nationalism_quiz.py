def run_quiz():
    """Runs a quiz on the chapter 'Nationalism in India'."""

    score = 0
    # Question 1
    print("\nQuestion 1: What does the term 'nationalism' primarily refer to?")
    print("a) Loyalty to a local community")
    print("b) A feeling of pride, unity, and allegiance to one's nation")
    print("c) Economic development of a country")
    print("d) Political ideologies of a specific party")
    answer1 = input("Your answer (a, b, c, or d): ").lower()
    if answer1 == 'b':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 2
    print("\nQuestion 2: Which event is considered the trigger for the rise of nationalism in India?")
    print("a) The Revolt of 1857")
    print("b) Partition of Bengal")
    print("c) The First World War")
    print("d) The launch of the Non-Cooperation Movement")
    answer2 = input("Your answer (a, b, c, or d): ").lower()
    if answer2 == 'c':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 3
    print("\nQuestion 3: What was the main reason for launching the Non-Cooperation Movement?")
    print("a) To demand complete independence immediately")
    print("b) To support the British war effort")
    print("c) To protest against the unjust policies of the British government and demand self-governance")
    print("d) To promote economic reforms")
    answer3 = input("Your answer (a, b, c, or d): ").lower()
    if answer3 == 'c':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 4
    print("\nQuestion 4: Who founded the Swaraj Party?")
    print("a) Mahatma Gandhi and Jawaharlal Nehru")
    print("b) C.R. Das and Motilal Nehru")
    print("c) Subhas Chandra Bose and Sardar Patel")
    print("d) Rajendra Prasad and Rajagopalachari")
    answer4 = input("Your answer (a, b, c, or d): ").lower()
    if answer4 == 'b':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 5
    print("\nQuestion 5: The Simon Commission was boycotted because:")
    print("a) It was formed in Britain")
    print("b) It supported the Indian National Congress")
    print("c) It had no Indian members")
    print("d) It recommended the partition of India")
    answer5 = input("Your answer (a, b, c, or d): ").lower()
    if answer5 == 'c':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 6
    print("\nQuestion 6: What was the main objective of the Salt Satyagraha?")
    print("a) To protest against the tax on land")
    print("b) To support the British salt industry")
    print("c) To protest against the British monopoly on salt production")
    print("d) To demand separate electorates")
    answer6 = input("Your answer (a, b, c, or d): ").lower()
    if answer6 == 'c':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 7
    print("\nQuestion 7: Who organized the Dalits into the Depressed Classes Association in 1930?")
    print("a) Mahatma Gandhi")
    print("b) Jawaharlal Nehru")
    print("c) Dr. B.R. Ambedkar")
    print("d) Vallabhbhai Patel")
    answer7 = input("Your answer (a, b, c, or d): ").lower()
    if answer7 == 'c':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 8
    print("\nQuestion 8: The Gandhi-Irwin Pact pertained to:")
    print("a) The partition of India")
    print("b) The Civil Disobedience Movement")
    print("c) The Non-Cooperation Movement")
    print("d) The Khilafat Movement")
    answer8 = input("Your answer (a, b, c, or d): ").lower()
    if answer8 == 'b':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 9
    print("\nQuestion 9: What does the term 'begar' refer to?")
    print("a) Tax on agricultural produce")
    print("b) Forced labor without payment")
    print("c) A type of salt")
    print("d) A religious tax")
    answer9 = input("Your answer (a, b, c, or d): ").lower()
    if answer9 == 'b':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 10
    print("\nQuestion 10: Which of the following was a consequence of the First World War on India?")
    print("a) Decrease in taxes")
    print("b) Increase in defense expenditure and introduction of income tax")
    print("c) Promotion of Indian industries")
    print("d) Better agricultural output")
    answer10 = input("Your answer (a, b, c, or d): ").lower()
    if answer10 == 'b':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # True/False Questions
    print("\nTrue/False Questions:")

    # Question 11
    print("\nQuestion 11: Nationalism emerged in India only after the First World War. (True/False)")
    answer11 = input("Your answer (True/False): ").lower()
    if answer11 == 'false':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 12
    print("\nQuestion 12: The Non-Cooperation Movement advocated for violent methods to achieve independence. (True/False)")
    answer12 = input("Your answer (True/False): ").lower()
    if answer12 == 'false':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 13
    print("\nQuestion 13: The Simon Commission was welcomed by all political parties in India. (True/False)")
    answer13 = input("Your answer (True/False): ").lower()
    if answer13 == 'false':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 14
    print("\nQuestion 14: The Salt Satyagraha started from Sabarmati Ashram and ended in Dandi. (True/False)")
    answer14 = input("Your answer (True/False): ").lower()
    if answer14 == 'true':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Question 15
    print("\nQuestion 15: The Muslim League supported the idea of a united India throughout the freedom struggle. (True/False)")
    answer15 = input("Your answer (True/False): ").lower()
    if answer15 == 'false':
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

    # Display final score
    print("\nQuiz complete!")
    print(f"Your final score is: {score}/15")

# Run the quiz
run_quiz()
