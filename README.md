# ctfbyp4ssp4s4r3l4

Entorno vulnerable a ataques de tipo **Business Logic**. 
Incluye una tienda _Flask_ y un _gateway_ de pagos para explotar la vulnerabilidad.

Este tipo de vulnerabilidades es por exceso de confianza en datos del cliente. (Broken Access Control).

### Estructura

Contiene 2 plantillas ya listas para ser explotadas

**Gateway** (sistema de pagos)
**Tienda**

## Configuracion

<code>pip install flask</code>

<code>cd tienda && python app.py</code>

<code>cd gateway && python app.py</code>

Abrir en el navegador http://localhost:5000
