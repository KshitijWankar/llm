text = """
Our Data Analyst course lasts for 6 months.
Students get access to all recorded classes.
Live classes happen from Monday to Friday.
Refund requests are accepted within 7 days of purchase.
Students must complete all assignments before placement support starts.
Eligible students receive minimum 3 interview opportunities.
"""
lines=text.strip().split("\n")
chhunks=[]
for i in range(0,len(lines),2):
    chunk="".join(lines[i:i+2])
    chhunks.append(chunk)
    #but every cchink is a list here but for rag we need to use every
    #chunk as a txt so what to do so we will join strings
for chunk in chhunks:
    print("CHUNK:")
    print(chunk)
    print()
