# Sophia 1.0 (o sophia.py)
es la primera versión de este proyecto. Implementa inyección de mensaje a una imágen mediante LSB (Less Significant Byte o Byte menos significativo) sin embargo es muy vulnerable a la ingeniería inversa.
Además, al decodificar la imágen se ve que los bytes donde se ha inyectado el mensaje son los únicos cuyos digitos de cada canal no acaban en 0 por lo que es sospechoso.
Lo bueno de esta versión es que implementa la inyección de archivos (inyección de contenido, no de comportamiento. El archivo no se ejecuta al abrir la imágen).

A modo de dato curioso esta versión en teoría sería la 1.3 por que antes de sacarla a github hice 3 cambios menores pero qye cada uno merecía su propia versión independiente.

# Sophia 2.0
Esta versión implementa un cambio importante con respecto a la anterior y es que ahora implementa encriptación real. Cada encriptación genera una semilla y a la hora de traducir el mensaje a dijitos inyectables se suma la semilla a cada digito y luego se inyecta la semilla dentro de la imágen para que el encriptador pueda averiguar cuál es la semilla y decodificar el mensaje.

Lo malo es el hecho de que mantiene el problema de la versión anterior, cada canal de no mensaje acaba en 0 por lo que tienes una imágen en la que el 90% de los canales acaban en 0 por lo que es sospechoso pero algo más seguro.

Sigue sin poder inyectar archivos, solo texto pero esta versión es muchísimo más segura que la 1.0

# Sophia 2.1
Los cambios de esta versión con respecto a la anterior son que se ha eliminado el problema de que el 90% de los canales acaban en 0. Ahora, se inyectan números aleatorios en los canales de no mensaje y no semilla y se delimita la semila y el mensaje con un terminador, que le indica al desencriptador que ha acabado el texto que le interesa.

Otro cambio grande es la creación de un tipo de dato Matrix (Matriz) para hacer más cómodo el manejo de matrices o arrays.

Sigue sin poder inyectar archivos
