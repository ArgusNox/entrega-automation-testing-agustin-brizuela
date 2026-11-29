# Requisitos y casos de prueba

## Épicas, features e historias de usuario

| Épica | Feature | Historia | Criterio de aceptación |
|---|---|---|---|
| EP-01 Compra en SauceDemo | FE-01 Acceso | HU-01 Como comprador quiero entrar a mi cuenta. | Con las credenciales públicas válidas se abre el inventario y hay productos. |
| EP-01 | FE-01 Acceso | HU-02 Como comprador quiero entender por qué se rechaza mi acceso. | Un par usuario/clave inválido muestra el mensaje de credenciales incorrectas y conserva la página de acceso. |
| EP-01 | FE-02 Catálogo | HU-03 Como comprador quiero identificar los productos y sus precios. | El catálogo tiene al menos un artículo, un nombre no vacío y un precio en dólares por artículo. La mochila y la luz de bicicleta están en la lista. |
| EP-01 | FE-03 Carrito | HU-04 Como comprador quiero llevar el producto que elegí al carrito. | Al agregar una unidad desde una sesión nueva, el carrito contiene solo ese producto con su precio. |
| EP-01 | FE-04 Checkout | HU-05 Como comprador quiero revisar y confirmar mi pedido. | El resumen contiene el producto elegido tras ingresar los datos de envío. Al finalizar se abre la página de confirmación con el agradecimiento. |
| EP-02 Integración HTTP | FE-05 Consulta de publicaciones | HU-06 Como consumidor de la API quiero consultar una publicación y distinguir un ID inexistente. | El ID conocido devuelve 200 y la publicación esperada. Un ID inexistente devuelve 404 con un objeto vacío. |
| EP-02 | FE-06 Escrituras simuladas | HU-07 Como consumidor quiero obtener la representación del alta. | POST devuelve 201, un ID entero positivo y los campos enviados. |
| EP-02 | FE-06 Escrituras simuladas | HU-08 Como consumidor quiero recibir confirmación de la baja simulada. | DELETE de un ID de muestra devuelve 200 y un objeto vacío. |

## Casos de UI

Cada fila empieza con Chrome nuevo y SauceDemo accesible. «Sesión válida» indica que la preparación de **esa misma prueba** hace login con el usuario de demostración. Los valores de producto, cliente y login negativo están en [los datos de prueba](../data/saucedemo.json).

| Caso | Precondición | Pasos | Resultado esperado |
|---|---|---|---|
| UI-01 | Formulario de acceso y credenciales públicas válidas. | Abrir SauceDemo, ingresar usuario y clave, pulsar Login. | URL de inventario y lista de productos con al menos un nombre. |
| UI-02 | Sesión válida. | Abrir el catálogo y leer los nombres y precios visibles. | Hay artículos, coinciden las cantidades de nombres y precios, los nombres tienen texto y los precios tienen signo de dólar y dos decimales. |
| UI-03 | Sesión válida. | Leer la lista de nombres y buscar los dos productos del JSON. | Figuran Sauce Labs Backpack y Sauce Labs Bike Light. |
| UI-04 | Sesión válida y carrito vacío. | Agregar el producto indicado, abrir el carrito y leer los nombres y precios. Repetir con sesión nueva por cada variante del JSON. | El único artículo coincide con la variante y aparece un precio en dólares. |
| UI-05 | Formulario de acceso y par inválido del JSON. | Ingresar las credenciales y pulsar Login. | El error contiene la explicación de usuario/clave incorrectos y la ruta sigue siendo la de acceso. |
| UI-06 | Sesión válida, carrito vacío y cliente ficticio. | Agregar la mochila, comprobarla en el carrito, pulsar Checkout, completar nombre, apellido y código postal, continuar, revisar el resumen y pulsar Finish. | El resumen contiene solo la mochila. Se abre `/checkout-complete.html` y aparece «Thank you for your order!». |

## Casos de API

Cada fila requiere acceso HTTPS a JSONPlaceholder. GET y DELETE usan recursos de muestra del servicio. Todos los casos validan el tipo de contenido JSON y el cuerpo, con timeout de conexión de 5 s y de lectura de 15 s.

| Caso | Precondición | Pasos | Resultado esperado |
|---|---|---|---|
| API-01 | Publicación de muestra 1 disponible. | Enviar GET a `/posts/1` y leer el JSON. | HTTP 200, objeto con id y userId iguales a 1, título conocido de la publicación y body de texto no vacío. |
| API-02 | Ruta de colección disponible. | Enviar POST a `/posts` con userId 1, título «Prueba QA» y cuerpo «Alta simulada». | HTTP 201, objeto con ID entero positivo y los tres valores enviados. |
| API-03 | Publicación de muestra 1 disponible. | Enviar DELETE a `/posts/1`. | HTTP 200 y objeto JSON vacío. |
| API-04 | El ID 999999 está fuera de los datos de muestra. | Enviar GET a `/posts/999999`. | HTTP 404 y objeto JSON vacío. |

El alta y la baja de JSONPlaceholder se simulan. Cada caso comprueba la respuesta inmediata. [Contrato público del servicio](https://jsonplaceholder.typicode.com/guide/).
