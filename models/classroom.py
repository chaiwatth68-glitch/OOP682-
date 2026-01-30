class Classroom:
    def __init__(self,name):
        self.name = name
        self.stundent = []
        
    def add_student(self,student):
        self.stundent.append(student)
        
    def __len__(self):
        return len(self.stundent)
    
    def __getitem__(self,index):
        return self.stundent[index]