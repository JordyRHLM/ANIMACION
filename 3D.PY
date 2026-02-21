import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Paso 1: Crear la figura
fig = plt.figure()

# Paso 2: Crear un plano 3D
plano = fig.add_subplot(111, projection='3d')

# Paso 3: Definir un PUNTO en el espacio
plano.scatter(4, 5, 6, c='green', marker='o')
plano.scatter(6,5,6, c='red', marker='o')
plano.scatter(4,5,4, c='green', marker='o')
plano.scatter(6,5,4, c='red', marker='o')

plano.scatter(4, 3, 6, c='green', marker='o')
plano.scatter(6,3,6, c='red', marker='o')
plano.scatter(4,3,4, c='green', marker='o')
plano.scatter(6,3,4, c='red', marker='o')

# Paso 4: Definir los límites
plano.set_xlim([0, 10])
plano.set_ylim([0, 10])
plano.set_zlim([0, 10])

# Paso 5: Mostrar los ejes
plano.set_xlabel("EJE X")
plano.set_ylabel("EJE Y")
plano.set_zlabel("EJE Z")

# Paso 6: Mostrar el gráfico
plt.show()
