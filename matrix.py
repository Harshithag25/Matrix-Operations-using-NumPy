import numpy as np

def matrix(a):
    rows=int(input("Enter number of rows: "))
    col=int(input("Enter number of columns: "))
    
    mat=[]
    print("Enter the values row by row: ")
    for i in range(rows):
        r=list(map(int,input(f"Row{i+1}: ").split()))
        if len(r)!=col:
            print("Number of columns must match the number of rows")
            return None
        mat.append(r)
    return np.array(mat) 

def operation():
    
    while True:
        print("-----Matrix Operations-----")  
        choice = int(input("\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Exit\nEnter choice (1-4): "))
        
        if choice == 4:
            print("Thank You! Exiting  the program...")
            break

        print("\nMatrix A:")
        matA = matrix("Matrix A")
        print("\nMatrix B:")
        matB = matrix("Matrix B")
        
        match choice:
            case 1:
                if matA.shape == matB.shape:
                    print("Result:\n", matA + matB)
                else:
                    print("Invalid size for addition.")
            case 2:
                if matA.shape == matB.shape:
                    print("Result:\n", matA - matB)
                else:
                    print("Invalid size for subtraction.")
            case 3:
                if matA.shape[1] == matB.shape[0]:
                    print("Result:\n", np.dot(matA, matB))
                else:
                    print("Matrix dimensions not compatible for multiplication.")
            case _:
                print("Invalid choice.")

if __name__ == "__main__":
    operation()