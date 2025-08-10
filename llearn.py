#8 queen prblem using backtracking algorithm

#check the queen is safe
def is_safe(board,col,row,n):
    
    #if queen is placed that row check
    i=col
    while i>=0:
        if board[row][i] == 1 :
            return False
        i -= 1

    #queen upper diagonal check 
    i=col
    j=row
    while i>=0 and j>=0:
        if board[j][i] == 1 :
            return False
        i -= 1 
        j -= 1    

    # queen loweer daigonal check
    i=col 
    j=row   
    while i>=0 and j<n:
        if board[j][i] == 1 :
            return False
        i -= 1 
        j += 1    
        
    return True


def queen(board,col,n):

    if col >=n:
        return True
    
    for row in range(n):
        if is_safe(board,col,row,n):
          board[row][col] = 1


          if queen(board,col+1,n):
              return True
          
          board[row][col] = 0

    return False      




n=4
board=[[0 for i in range(n)] for j in range(n)]

solution = queen(board,0,n)
if solution == True :
   for i in range(n):
    for j in range(n):
        print(board[i][j],end=" ")
    print()



