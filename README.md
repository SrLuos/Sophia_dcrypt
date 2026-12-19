# Sophia_dcrypt
Un proyecto personal hecho específicamente para encriptar y ofuscar mensajes o texto de manera irrastreable. La versión 1.3 no implementaba un sistema de encriptación lo suficientemente seguro por lo que hice la versión 2.0, cuyo algoritmo de inyección de imágen es más complejo. Aún existen vulnerabilidades e iré actualizando este proyecto a medida que se me vayan ocurriendo más medidas de protección de mensaje.

Se puede usar tanto importándolo a otro programa como ejecutándolo como un archivo .py común

## Importado
Si se importa este proyecto a otro programa que lo necesite (como una página web o un gestor de contraseñas) tiene el mismo comportamiento que un módulo predetermiado de python.
NOTA: En caso de error por que no encuentra el módulo cambia el nombre del archivo sin problemas

from Sophia(2.0) import encriptar, desencriptar
encriptar(texto, ruta_plantilla, ruta_salida="DatosCifrados.png")
siendo texto el mensaje a encriptar, ruta_plantilla la ruta de la imágen donde vas a inyectar el mensaje y ruta_salida la ruta donde se guardará la imágen con los datos inyectados

from Sophia(2.0) import encriptar, desencriptar
desencriptar(ruta, longitud, ruta_output=None)
siendo ruta la ruta de la imágen a desencriptar, la longitud el tamaño del mensaje en caracteres y la ruta_output si quieres que el mensaje se redirija a un archivo

## Ejecutado
Te preguntará por terminal que introduzcas la contraseña y la ruta ruta de la imágen donde se inyectarán los datos para luego guardar la imágen original pero con los datos inyectados y la contraseña que hayas puesto en caso de que la desencriptación haya sido satisfactoria

## NOTAS
no tiene por qué ser una contrasña, puede ser un texto cualquiera. Pero asegurate de saber cuántos caracteres tiene puesto que en esta versión del proyecto el desencriptador no puede funcionar sin la longitud del mensaje.

Otra vulnerabilidad es que se puede conocer la longitud del mensaje simplemente sabiendo donde empiezan los pixeles de la imágen a acabar siempre en 0. Por lo que un atacante que quiera averiguar el mensaje simplemente puede hacer ingeniería inversa para hayar el código del desencriptador (aún que es complicado se puede).

Un pequeño problema es que no es compatible con la ofuscación de archivos (aún) como lo era la versión anterior, adaptaré eso.
También tengo pensado hacerle una interfaz gráfica, pero eso quedará para más adelante
