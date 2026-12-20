---
title: "Cómo conectarse"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Cómo conectarse a Akatsuki: Patcher

- Descarga el Akatsuki Patcher; puedes encontrarlo [aquí](https://akatsuki.gg/patcher).
- Ejecuta el Akatsuki Patcher.
- ¡Disfruta jugando a osu! en Akatsuki!

El patcher nos envía información técnica, tal como se describe en nuestra [política de privacidad](https://akatsuki.gg/doc/privacy).

## Cómo conectarse a Akatsuki: acceso directo de Windows

- Busca la aplicación `osu!.exe` en tu ordenador.
- Haz clic derecho en el archivo `osu!.exe` y selecciona **Crear acceso directo**.
- Haz clic derecho en el acceso directo que acabas de crear y selecciona **Propiedades**.
- En **Propiedades**, añade `-devserver akatsuki.gg` al campo **Destino**.
- Haz clic en el botón **Aplicar** para guardar los cambios.
- Cierra la ventana de **Propiedades**.
- Inicia el juego desde el acceso directo.
- ¡Disfruta jugando a osu! en Akatsuki!

¡También puedes ver un tutorial en vídeo [aquí](https://youtu.be/vN8zqgmN_kI)!

## Cómo conectarse a Akatsuki: Linux 

- Abre tu script de inicio de osu!.
- Si `"$@"` no aparece ya después de `osu!.exe`, añádelo. Por ejemplo, cambia `wine osu\!.exe` por `wine osu\!.exe "$@"`.
- Al ejecutar el script, añade `-devserver akatsuki.gg`. Por ejemplo, si sueles usar `./osu.sh` para iniciar osu!, ejecuta `./osu.sh -devserver akatsuki.gg`.

Si solo juegas en Akatsuki, puedes reemplazar `"$@"` por `-devserver akatsuki.gg`. ¡Así no tendrás que escribir la dirección del servidor cada vez que quieras jugar!

## Cómo conectarse a Akatsuki: macOS

### Si ejecutas `osu!.exe` directamente: 
- Busca **EXE Flags** en las propiedades del archivo.
- Añade `-devserver akatsuki.gg` al cuadro de argumentos.
- Guarda los cambios y ejecútalo con normalidad.
- ¡Disfruta jugando a osu! en Akatsuki!

### Si ejecutas `osu!.exe` mediante un archivo bat (`execute.bat`):
- Abre el **archivo bat** en un editor de archivos.
- Añade `-devserver akatsuki.gg` en la misma línea que start `C:\osu!\osu!.exe`.
- Guarda los cambios y ejecútalo con normalidad.
- ¡Disfruta jugando a osu! en Akatsuki!

## Cómo volver a Bancho:

- Elimina el comando `-devserver akatsuki.gg` del acceso directo que usas para iniciar osu!.

Se recomienda tener al menos dos accesos directos: uno para el [servidor oficial](https://osu.ppy.sh) y otro para Akatsuki. Por motivos de seguridad, cada vez que cambies de servidor tendrás que volver a introducir tus datos de inicio de sesión.

## Solución de problemas:

- Si tienes algún problema, ¡no dudes en contactarnos a través de nuestro [Discord](https://akatsuki.gg/discord)!
