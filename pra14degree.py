class Degree:
    def getDegree(self):
        print("I got a degree")

class Undergraduate(Degree):
    def getDegree(self):
        print("I am an Undergraduate")

class Postgraduate(Degree):
    def getDegree(self):
        print("I am a Postgraduate")

# Main program
if __name__ == "__main__":
    degree = Degree()
    degree.getDegree()  # Output: I got a degree
    
    undergrad = Undergraduate()
    undergrad.getDegree()  # Output: I am an Undergraduate
    
    postgrad = Postgraduate()
    postgrad.getDegree()  # Output: I am a Postgraduate
