

capitals = { "USA": "washignton dc ",
            "kenya": "Nairobi ",
            "Uganda": "kampala"}
            

if capitals.get("jamaica"):
    print("capital exists")
else: 
    print("capital does not exist") 

capitals.update( { "Tanzania ": " dar elsalaam" ,
                  "South africa": "cape town"})


print(capitals)