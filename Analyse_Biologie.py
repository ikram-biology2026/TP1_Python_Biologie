print ("Bonjour a tous les biologistes!")
import numpy as np
heures=np.array([0,1,2,3,4,5])
cellules=np.array([100,150,210,300,430,600])
print("Heures:",heures)
print("Cellules:",cellules)
croissance_moyenne=np.mean(np.diff(cellules))
print("Crossance moyenne:",croissance_moyenne)
import matplotlib.pyplot as plt
plt.plot(heures,cellules,
         marker='o',color='green')
plt.title("Croissance cellulaire au fil du temps")
plt.ylabel("Temps(heures)")
plt.xlabel("Nombre de cellules")
plt.grid(True)
plt.show()