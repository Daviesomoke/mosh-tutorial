
num_pud= ( (1 , 2 , 3 ),
          (4 , 5 , 6 ),
           (7 , 8 , 9 ),
            ("* " , 0 , "#") )


for collection in num_pud:
    for row in collection:
        print(row, end=" ") 
    print()      
       