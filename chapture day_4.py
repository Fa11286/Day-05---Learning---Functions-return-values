 
job = [
 {"company": "amazone" , "status": "applied"},
 {"company": "apple" , "status": "saved"},
 {"company": "samsung" , "status": "saved"},
 {"company": "google", "status": "saved"},
 {"company": "nokia", "status": "applied"}
 ]

def count_status(jobs, status) :
 count = 0
 for item in job :
  if item ["status"] == status :
   count += 1 
 return count

saved = count_status(job,"saved")
applied = count_status(job,"applied")
print("saved" , saved)
print("job" , applied)
