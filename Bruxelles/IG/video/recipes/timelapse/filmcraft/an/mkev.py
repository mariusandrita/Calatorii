import csv
ev=[("DJI_0075","SERVE","waiter",1.3,2.5),
("DJI_0077","PICKUP","Marius",0.35,0.90),("DJI_0077","PICKUP","Stefi",2.25,2.75),
("DJI_0077","PICKUP","Marius",5.30,5.90),("DJI_0077","PICKUP","Stefi",13.60,14.65),
("DJI_0077","PICKUP","Marius",21.25,21.85),("DJI_0077","PICKUP","Stefi",23.95,24.65),
("DJI_0077","PICKUP","Stefi",30.30,30.75),("DJI_0077","PICKUP","Stefi",39.40,39.80),
("DJI_0077","PICKUP","Marius",58.15,58.60),("DJI_0077","PICKUP","Stefi",63.75,64.75),
("DJI_0077","PICKUP","Stefi",73.25,74.25),("DJI_0077","PICKUP","Marius",76.95,77.35),
("DJI_0077","PICKUP","Stefi",78.60,79.00),("DJI_0077","PICKUP","Stefi",86.70,87.30),
("DJI_0077","PICKUP","Stefi",89.30,89.75),("DJI_0077","PICKUP","Stefi",93.30,94.05)]
rows=[]
for c,t,w,a,b in ev:
    rows.append((c,t,w,a,b))
    if t=="PICKUP": rows.append((c,"PUTDOWN",w,round(b-0.2,2),b))
rows.sort(key=lambda r:(r[0]!="DJI_0075",r[3]))
with open("events.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow("clip type who t_start t_end".split()); w.writerows(rows)
