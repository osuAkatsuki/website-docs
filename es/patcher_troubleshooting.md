---
title: "Solución de problemas del patcher"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## ¡No puedo activar los misses ni los fallos con Relax al usar el patcher!
Si no ves las dos opciones de "Akatsuki" en la parte superior del menú de opciones, significa que el patcher en realidad no se ha cargado en el juego. Normalmente se debe a que Windows Defender detecta por error los archivos del patcher como maliciosos. Como es poco lo que podemos hacer para remediarlo, la única forma de solucionar este problema es desactivar Windows Defender **temporalmente**:

- Abre el menú de configuración de **Seguridad de Windows**: abre el **menú Inicio** y escribe "Seguridad de Windows".
- Selecciona **Protección contra virus y amenazas**.
- En **Configuración de protección contra virus y amenazas**, selecciona **Administrar la configuración**.
- Desactiva la **Protección en tiempo real**.
- Vuelve a descargar el patcher desde la [página de descarga oficial](https://akatsuki.gg/patcher).

Ten en cuenta que la protección en tiempo real se volverá a activar automáticamente al cabo de un tiempo, así que, para evitar que el problema se repita, te recomendamos excluir el archivo del patcher de Windows Defender:

- En el mismo menú de **Configuración de protección contra virus y amenazas**, baja hasta que veas **Exclusiones**.
- Selecciona **Agregar o quitar exclusiones** (puede que tengas que conceder privilegios de administrador a la aplicación).
- Selecciona **Agregar exclusión** > **Archivo** y elige el archivo ejecutable del patcher.
- Puede que también tengas que excluir la carpeta temporal, que también contiene archivos necesarios para el patcher:
- Selecciona **Agregar exclusión** > **Carpeta** y escribe `%temp%` en la barra de direcciones de la parte superior.
- Haz clic en **Seleccionar carpeta**.

## ¡No puedo jugar ningún beatmap al usar el patcher! ("Beatmap could not be loaded successfully")
Para solucionar este problema, tienes que volver a indicar la ubicación de tu carpeta de osu! desde el patcher:

- Abre el archivo ejecutable del patcher.
- Haz clic en la opción **Locate** (localizar) y ve hasta tu carpeta de osu!.
- Haz clic en **Seleccionar carpeta**.
- Inicia osu! con el patcher.

## ¡No puedo iniciar el patcher! (OS Error 10061)
Estás intentando iniciar una versión antigua del patcher que ya no es compatible. Descarga la última versión del patcher desde la [página de descarga oficial](https://akatsuki.gg/patcher).

## ¡Sigo teniendo problemas!
Si sigues teniendo problemas después de seguir esta guía, abre un ticket en nuestro [Discord](https://akatsuki.gg/discord) y describe el problema. ¡Haremos todo lo posible por ayudarte!
