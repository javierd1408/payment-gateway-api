# Payment Gateway Core API

Una API RESTful de alto rendimiento diseñada para la gestión de transacciones financieras. Este proyecto demuestra la implementación de patrones críticos en sistemas distribuidos como la idempotencia, el manejo de estados de transacciones y la seguridad en el tratamiento de datos sensibles.

## 🚀 Key Features

*   **⚡ Asynchronous Core**: Construido sobre FastAPI y SQLAlchemy Async para máxima concurrencia.
*   **🛡️ Idempotency Logic**: Implementación de Idempotency-Key en headers para prevenir duplicidad de pagos.
*   **🔐 Security First**: Simulación de hashing para datos sensibles y validación estricta de esquemas con Pydantic.
*   **🔄 Transaction Lifecycle**: Manejo de estados (Pending, Completed, Failed) mediante simulación de webhooks asíncronos.
*   **🐳 Dockerized**: Entorno completamente autocontenido con Docker y Docker Compose.

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Framework** | FastAPI |
| **Database** | PostgreSQL (Async driver `asyncpg`) |
| **Containerization** | Docker / Docker Compose |
| **Validation** | Pydantic v2 |

## 📂 Guía de Instalación

1.  **Clonar el repositorio**:
    ```bash
    git clone https://github.com/your-username/payment-gateway-api.git
    cd payment-gateway-api
    ```

2.  **Levantar servicios**:
    ```bash
    docker-compose up --build -d
    ```

3.  **Acceder a la documentación**:
    Navega a [http://localhost:8000/docs](http://localhost:8000/docs) para ver la interfaz interactiva de Swagger.

## 💻 Guía de Uso y Pruebas

Para entender el flujo de la pasarela y probar su robustez, puedes utilizar los siguientes comandos.

### 1. Crear un Pago

Genera una nueva transacción enviando una petición `POST` con la clave de idempotencia en el header.

```bash
curl -X 'POST' \
  'http://localhost:8000/payments/' \
  -H 'accept: application/json' \
  -H 'Idempotency-Key: mi-clave-unica-123' \
  -H 'Content-Type: application/json' \
  -d '{
  "amount": 150.50,
  "currency": "USD",
  "description": "Compra de prueba",
  "payment_method": "4111222233334444"
}'
```

*El sistema te devolverá el objeto creado en estado `PENDING` junto con un `id`. Guárdalo para los próximos pasos.*

### 2. Comprobar Idempotencia (Evitar pagos dobles)

Vuelve a ejecutar exactamente el mismo comando anterior. 
Verás que la API **no crea un pago nuevo**. Al detectar la misma `Idempotency-Key`, te devuelve exitosamente el pago ya existente. 

Si cambias la `Idempotency-Key` en el header a algo distinto (ej. `mi-clave-unica-124`), la API la tratará como una transacción nueva e independiente.

### 3. Simular el Webhook del Banco

Usa el simulador para emular la respuesta de confirmación de un banco, procesando la transacción asíncronamente. Reemplaza `<TU_PAYMENT_ID>` con el `id` obtenido en el paso 1.

```bash
curl -X 'POST' \
  'http://localhost:8000/webhooks/simulator' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "payment_id": "<TU_PAYMENT_ID>"
}'
```

### 4. Consultar el Estado Final

Para verificar el ciclo de vida, consulta cómo quedó tu transacción tras ser procesada:

```bash
curl -X 'GET' \
  'http://localhost:8000/payments/<TU_PAYMENT_ID>' \
  -H 'accept: application/json'
```
*Verás que el estado (`status`) ya no es `PENDING`, sino que cambió a `COMPLETED` o `FAILED` dependiendo de la simulación.*
