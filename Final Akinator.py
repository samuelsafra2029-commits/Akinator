print('Hello, what is your name?') #asking their name
name = input("Type your name ")
print("Understood, " + name)

print('Type Y for yes and N for no')

while True:
    piece = input("Is it a chess piece? (Y/N): ") #asking if chess piece

    if piece != "Y" and piece != "N":
        print("Please input a captial Y or N")
    else:
        break

if piece == "N":

    while True:
        opening = input("Is it an opening? (Y/N): ") #seeing if its opening or move

        if opening != "Y" and opening != "N":
            print("Please input a captial Y or N")
        else:
            break

    if opening == "Y":

        while True:
            nf3 = input("Does it start with 1.e4 e5 2.Nf3? (Y/N): ")

            if nf3 != "Y" and nf3 != "N":
                print("Please input a captial Y or N")
            else:
                break

        if nf3 == "Y":

            while True:
                nc6 = input("Does Black respond with Nc6? (Y/N): ")

                if nc6 != "Y" and nc6 != "N":
                    print("Please input a captial Y or N")
                else:
                    break

            if nc6 == "Y":

                while True:
                    move3 = input("Is White's third move Bb5? (Y/N): ")

                    if move3 != "Y" and move3 != "N":
                        print("Please input a captial Y or N")
                    else:
                        break

                if move3 == "Y":
                    print("Ruy Lopez")

                else:

                    while True:
                        d4 = input("Is the third move d4? (Y/N): ")

                        if d4 != "Y" and d4 != "N":
                            print("Please input a captial Y or N")
                        else:
                            break

                    if d4 == "Y":
                        print("Scotch Game")

                    else:

                        while True:
                            bc4 = input("Is the third move Bc4? (Y/N): ")

                            if bc4 != "Y" and bc4 != "N":
                                print("Please input a captial Y or N")
                            else:
                                break

                        if bc4 == "Y":
                            print("Italian Game")

                        else:
                            print("I don't know I give up") #couldn't figure out their opening so giving up
                            opening_name = input("What was the opening? ")
                            print("ah the old " + opening_name + " opening")

            else:

                while True:
                    nf6 = input("Does Black play Nf6? (Y/N): ")

                    if nf6 != "Y" and nf6 != "N":
                        print("Please input a captial Y or N")
                    else:
                        break

                if nf6 == "Y":
                    print("Petrov's Defense")
                else:
                    print("Philidor Defense")

        else:

            while True:
                nc3 = input("Does White play Nc3 on move 2? (Y/N): ")

                if nc3 != "Y" and nc3 != "N":
                    print("Please input a captial Y or N")
                else:
                    break

            if nc3 == "Y":
                print("Vienna Game")

            else:

                while True:
                    bc4 = input("Does White play Bc4 on move 2? (Y/N): ")

                    if bc4 != "Y" and bc4 != "N":
                        print("Please input a captial Y or N")
                    else:
                        break

                if bc4 == "Y":
                    print("Bishop's Opening")

                else:

                    while True:
                        f4 = input("Does White play f4 on move 2? (Y/N): ")

                        if f4 != "Y" and f4 != "N":
                            print("Please input a captial Y or N")
                        else:
                            break

                    if f4 == "Y":
                        print("King's Gambit")

                    else:

                        while True:
                            qxd4 = input("Does White recapture with Qxd4? (Y/N): ")

                            if qxd4 != "Y" and qxd4 != "N":
                                print("Please input a captial Y or N")
                            else:
                                break

                        if qxd4 == "Y":
                            print("Center Game")

                        else:
                            print("I don't know I give up")
                            opening_name = input("What was the opening? ")
                            print("ah the old " + opening_name + " opening")

    else:

        while True:
            en_passant = input("Does it use a pawn? (Y/N): ")

            if en_passant != "Y" and en_passant != "N":
                print("Please input a captial Y or N")
            else:
                break

        if en_passant == "N":
            print("Castle")

        else:

            while True:
                promote = input("Does it change a piece? (Y/N): ")

                if promote != "Y" and promote != "N":
                    print("Please input a captial Y or N")
                else:
                    break

            if promote == "N":
                print("En Passant")
            else:
                print("Promote")

else:

    while True:
        three = input("Is the chess piece worth three points? (Y/N): ")

        if three != "Y" and three != "N":
            print("Please input a captial Y or N")
        else:
            break

    if three == "Y":

        while True:
            l_shape = input("Does it move in an L shape? (Y/N): ")

            if l_shape != "Y" and l_shape != "N":
                print("Please input a captial Y or N")
            else:
                break

        if l_shape == "Y":
            print("Knight")
        else:
            print("Bishop")

    else:

        while True:
            five = input("Is it worth five points? (Y/N): ")

            if five != "Y" and five != "N":
                print("Please input a captial Y or N")
            else:
                break

        if five == "Y":
            print("Rook")

        else:
            attempts = 0

            while True:
                backwards = input("Can it move backwards? (Y/N): ")

                if backwards != "Y" and backwards != "N":
                    attempts += 1

                    if attempts > 3:
                        print("Its not that hard type capital Y or capital N how hard is it to understand")
                    else:
                        print("Please input a captial Y or N")

                else:
                    break

            if backwards == "N":
                print("Pawn")

            else:

                while True:
                    captured = input("Can it be captured? (Y/N): ")

                    if captured != "Y" and captured != "N":
                        print("Please input a captial Y or N")
                    else:
                        break

                if captured == "N":
                    print("King")
                else:
                    print("Queen")
