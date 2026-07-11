# 🎲 Gacha API - Flujo CI/CD con GitHub Actions

## 📌 Descripción del Proyecto
Este repositorio contiene una API ligera para el cálculo de probabilidades de un sistema Gacha, acompañada de un flujo completo de Integración y Entrega Continua (CI/CD) orquestado 100% en la nube mediante GitHub Actions.

## 🏢 Caso de Estudio y Relevancia
En la industria de los videojuegos, el modelo de monetización Gacha depende de algoritmos probabilísticos precisos. Un error en la tasa base de obtención de personajes (ej. 0.6%) puede resultar en pérdidas económicas masivas para la empresa o en la destrucción de la confianza de la comunidad. 

**Justificación del CI/CD:** El pipeline implementado es de alta relevancia porque actúa como una barrera de seguridad crítica. Garantiza que ninguna modificación en la fórmula matemática llegue a los servidores de producción sin antes pasar por una batería de pruebas unitarias estrictas, protegiendo así la integridad de la economía del sistema.

## ⚙️ Arquitectura y Tecnologías
* **Lenguaje de Programación:** Python 3.9
* **Pruebas Unitarias:** Pytest (Validación de reglas de negocio y límites matemáticos).
* **Contenerización:** Docker (Imagen ligera y portable).
* **Orquestador CI/CD:** GitHub Actions (Infraestructura como código y automatización Serverless).

## 🚀 Flujo del Pipeline 
El archivo de configuración `.github/workflows/ci-cd.yml` automatiza las siguientes etapas ante cada evento de código en la rama principal:

* **Checkout:** Clonación del repositorio en un entorno virtual efímero bajo demanda.
* **Setup de Entorno:** Configuración de la versión específica del lenguaje.
* **Instalación de Dependencias:** Preparación del entorno de validación.
* **Testing Estratégico:** Ejecución de pruebas automatizadas que validan la matemática del sistema (incluyendo el manejo seguro de excepciones).
* **Docker Build:** Tras confirmar la calidad del código, se empaqueta la aplicación en una imagen inmutable, lista para su despliegue continuo en cualquier servidor.

---
*Proyecto desarrollado para la evaluación de arquitecturas de automatización y despliegue continuo.*
