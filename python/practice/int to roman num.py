# Converts Integers up to 100 into roman numerals

class IntToRoman():
    def __init__(self):
        self.integer = int(0)
        self.roman = []
        self.converter = []

    def convert(self):
        self.roman = []
        self.converter = []

        integer = int(input())

        for digit in str(integer):
            self.converter.append(int(digit))

        while True:
            # If integer is with 2 digits
            if len(self.converter) == 2:
                tens = self.converter[0]
                ones = self.converter[1]

                # First digit (tens)
                if tens < 5:
                    if tens != 4:
                        for t in range(0,tens):
                            self.roman.append("X")
                    else:
                        self.roman.append("XL")
                elif tens >= 5 and tens < 10:
                    if tens - 5 < 4:
                        self.roman.append("L")
                        for t in range(0,tens-5):
                            self.roman.append("X")
                    else:
                        self.roman.append("XC")
                
                # Second digit (ones)
                if ones < 5:
                    if ones != 4:
                        for o in range(0,ones):
                            self.roman.append("I")
                    else:
                        self.roman.append("IV")
                elif ones >= 5 and ones < 10:
                    if ones - 5 < 4:
                        self.roman.append("V")
                        for o in range(0,ones-5):
                            self.roman.append("I")
                    else:
                        self.roman.append("IX")
           

            # If integer is 1 digit
            elif len(self.converter) == 1:
                ones = self.converter[0]

                # if digit is smaller than 5
                if ones < 5:

                    # and not 4
                    if ones != 4:
                        for o in range(0,ones):
                            self.roman.append("I")
                    # is 4
                    else:
                        self.roman.append("IV")

                # if digit is bigger than, or equal to 5, but less than 10      
                elif ones >= 5 and ones < 10:

                    # for numbers between 5 to 8
                    if ones - 5 < 4:
                        self.roman.append("V")
                        for o in range(0,ones-5):
                            self.roman.append("I")

                    # if digit is 9        
                    else:
                        self.roman.append("IX")
            break    

        # Turns list into string and prints it       
        result_roman = ''.join(self.roman)
        print(result_roman)

IntToRoman().convert()
        