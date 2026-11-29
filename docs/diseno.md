# Requisitos y casos de prueba

## Épicas, features e historias de usuario

| Épica | Feature | Historia | Criterio de aceptación |
|---|---|---|---|
| EP-01 Compra en SauceDemo | FE-01 Acceso | HU-01 Como comprador, quiero iniciar sesión para ver los productos. | Con las credenciales válidas, se abre el inventario y aparece al menos un producto. |
| EP-01 | FE-01 Acceso | HU-02 Como comprador, quiero saber por qué no puedo iniciar sesión. | Con un usuario y una clave incorrectos, aparece un mensaje de error y sigue abierta la página de acceso. |
| EP-01 | FE-02 Catálogo | HU-03 Como comprador, quiero ver los productos y sus precios. | El catálogo muestra al menos un artículo. Cada uno tiene nombre y precio en dólares. También aparecen la mochila y la luz de bicicleta. |
| EP-01 | FE-03 Carrito | HU-04 Como comprador, quiero agregar al carrito el producto que elegí. | Cada prueba agrega un producto desde una sesión nueva. En el carrito aparece solo ese producto y su precio. |
| EP-01 | FE-04 Checkout | HU-05 Como comprador, quiero revisar y confirmar mi pedido. | Después de completar los datos de envío, el resumen muestra el producto elegido. Al confirmar, aparece la página de agradecimiento. |
| EP-02 Integración HTTP | FE-05 Consulta de publicaciones | HU-06 Como usuario de la API, quiero consultar una publicación y reconocer cuando no existe. | La publicación 1 devuelve 200 y los datos esperados. Un ID inexistente devuelve 404 y un objeto vacío. |
| EP-02 | FE-06 Escrituras simuladas | HU-07 Como usuario de la API, quiero comprobar la respuesta al crear una publicación. | POST devuelve 201, un ID entero positivo y los datos enviados. |
| EP-02 | FE-06 Escrituras simuladas | HU-08 Como usuario de la API, quiero comprobar la respuesta al eliminar una publicación. | DELETE devuelve 200 y un objeto vacío. |

## Casos de UI

Cada prueba abre una ventana nueva de Chrome. En las filas que indican «sesión iniciada», esa misma prueba hace login con el usuario de demostración. Los productos, los datos de envío y las credenciales inválidas están en [saucedemo.json](../data/saucedemo.json).

| Caso | Precondición | Pasos | Resultado esperado |
|---|---|---|---|
| UI-01 | Formulario de acceso abierto y credenciales válidas. | Ingresar el usuario y la clave y pulsar Login. | Se abre `/inventory.html` y aparece al menos un producto. |
| UI-02 | Sesión iniciada. | Leer los nombres y precios del catálogo. | Hay al menos un producto. Cada nombre tiene texto y cada precio aparece en dólares con dos decimales. |
| UI-03 | Sesión iniciada. | Revisar los nombres y compararlos con los dos productos del JSON. | Aparecen Sauce Labs Backpack y Sauce Labs Bike Light. |
| UI-04 | Sesión iniciada y carrito vacío. | Agregar el producto indicado, abrir el carrito y revisar el nombre y el precio. La prueba se repite con una sesión nueva para cada producto del JSON. | El carrito muestra solo el producto elegido y su precio en dólares. |
| UI-05 | Formulario de acceso abierto y credenciales inválidas del JSON. | Ingresar el usuario y la clave y pulsar Login. | Aparece el mensaje de error y la página sigue en la ruta de acceso. |
| UI-06 | Sesión iniciada, carrito vacío y datos de envío de ejemplo. | Agregar la mochila, revisar el carrito, pulsar Checkout, completar los datos de envío, continuar y revisar el resumen. Después, pulsar Finish. | El resumen muestra solo la mochila. Se abre `/checkout-complete.html` con el mensaje «Thank you for your order!». |

## Casos de API

Las pruebas de API necesitan conexión HTTPS a JSONPlaceholder. GET y DELETE usan datos de ejemplo. En todos los casos se revisan el código, el JSON y los tiempos de espera: 5 segundos para conectar y 15 para recibir la respuesta.

| Caso | Precondición | Pasos | Resultado esperado |
|---|---|---|---|
| API-01 | JSONPlaceholder responde y la publicación 1 está disponible. | Consultar `/posts/1` con GET. | Devuelve HTTP 200 y un objeto con id y userId iguales a 1, el título esperado y un body con texto. |
| API-02 | La ruta de publicaciones está disponible. | Enviar un POST a `/posts` con userId 1, título «Prueba QA» y texto «Alta simulada». | Devuelve HTTP 201, un ID entero positivo y los datos enviados. |
| API-03 | La publicación 1 está disponible. | Enviar DELETE a `/posts/1`. | Devuelve HTTP 200 y un objeto JSON vacío. |
| API-04 | No existe una publicación con ID 999999. | Consultar `/posts/999999` con GET. | Devuelve HTTP 404 y un objeto JSON vacío. |

JSONPlaceholder simula las operaciones POST y DELETE. Las pruebas solo comprueban la respuesta de cada petición. [Guía del servicio](https://jsonplaceholder.typicode.com/guide/).
