# ⚡ CLOUD CONTRA: Serverless Commando

![AWS Amplify](https://img.shields.io/badge/AWS_Amplify-Hosting-FF9900)
![AWS Lambda](https://img.shields.io/badge/AWS_Lambda-Python_3.12-FF9900)
![Amazon DynamoDB](https://img.shields.io/badge/Amazon_DynamoDB-NoSQL-4053D6)
![Amazon Bedrock](https://img.shields.io/badge/Amazon_Bedrock-GenAI-00A88F)
![HTML5 Canvas](https://img.shields.io/badge/HTML5_Canvas-2D_Engine-E34F26)
![Tone.js](https://img.shields.io/badge/Tone.js-Chiptune_Audio-38BDF8)
![Status](https://img.shields.io/badge/status-Live_Demo-22C55E)

> **Hackathon AWS desde Cero (Código Facilito x AWS) — Reto 4: Videojuegos**

🌐 **Demo en Vivo (AWS Amplify):** <https://cloud-contra-game.amplify.app>

**Cloud Contra** es un videojuego arcade web *Run & Gun* estilo años 80 jugable de principio a fin desde el navegador, ambientado en la defensa de una infraestructura cloud. Combina 4 niveles con mecánicas variadas, sistema de puntos de control (*Checkpoints*), audio sintetizado en tiempo real y una arquitectura **100% Serverless en AWS**.

## 🛠️ Tecnologías Utilizadas

### ☁️ Servicios en la Nube (AWS)
![AWS Amplify](https://img.shields.io/badge/AWS_Amplify-Hosting-FF9900)
![AWS Lambda](https://img.shields.io/badge/AWS_Lambda-Function_URL-FF9900)
![Amazon DynamoDB](https://img.shields.io/badge/Amazon_DynamoDB-CloudContraScores-4053D6)
![Amazon Bedrock](https://img.shields.io/badge/Amazon_Bedrock-Titan_Text-00A88F)

### 💻 Frontend, Backend y Audio
![HTML5](https://img.shields.io/badge/HTML5-Canvas_2D-E34F26)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-UI-06B6D4)
![Python](https://img.shields.io/badge/Python-3.12_+_Boto3-3776AB)
![Tone.js](https://img.shields.io/badge/Tone.js-14.8-8B5CF6)

## 🎮 Características del Juego (Reto 4)

* **4 Niveles Completos con Progresión Dinámica:**
  1. **Nivel 1 — Ciudad Nocturna:** Combate a pie con saltos sobre azoteas, comandos terrestres, artilleros pesados y francotiradores apostados cada 5 edificios.
  2. **Nivel 2 — Autopista Cloud (Jeep de Guerra):** Conducción armada saltando barricadas/barriles y enfrentando motocicletas enemigas.
  3. **Nivel 3 — Asalto Aéreo (Helicóptero):** Vuelo táctico con el comando colgado de la compuerta lateral enfrentando baterías antiaéreas y aviones caza.
  4. **Nivel 4 — Colinas Blindadas (Tanque Pesado):** Terreno escarpado con inclinación física dinámica del cañón contra tanquecitos enemigos y el Jefe Final Supremo.
* **Power-Ups Temáticos de AWS:** Cápsulas aéreas destructibles que otorgan disparo múltiple (**AWS Lambda `[L]`**) y rayo láser perforante (**Amazon Bedrock `[B]`**).
* **Sistema de Checkpoints:** Guardado automático del progreso por nivel.
* **Audio Retro Sintetizado:** Banda sonora Synthwave/Chiptune ochentera y efectos de sonido generados mediante `Tone.js` (cero archivos externos).

## ☁️ Arquitectura en AWS

```text
+-----------------------+       HTTPS / JSON        +------------------------+
|   Navegador Web       | ------------------------> |   AWS Lambda           |
|   (AWS Amplify)       | <------------------------ |   (Function URL + API) |
+-----------------------+                           +-----+------------+-----+
                                                          |            |
                                        PutItem / Scan    |            | InvokeModel
                                                          v            v
                                            +-----------------+  +------------------+
                                            | Amazon DynamoDB |  |  Amazon Bedrock  |
                                            | (Top Scores DB) |  | (Titan Text AI)  |
                                            +-----------------+  +------------------+
```

### Detalle de los Servicios

1. **AWS Amplify Hosting:** Alojamiento web estático de alta disponibilidad para el frontend (`https://cloud-contra-game.amplify.app`).
2. **AWS Lambda (Function URL):** Backend serverless en Python 3.12 (`boto3`) con CORS habilitado para gestionar `GET /scores` y `POST /scores`.
3. **Amazon DynamoDB:** Base de datos NoSQL (`CloudContraScores`) para persistir el ranking global de jugadores con latencia de milisegundos.
4. **Amazon Bedrock:** Generación de reportes tácticos personalizados mediante IA generativa al finalizar la partida.

## 🚀 Estructura del Repositorio


## Imagen del juego en progreso


<img width="1145" height="797" alt="image" src="https://github.com/user-attachments/assets/16e10dd8-80cc-4767-9fbb-b315ffbe8a07" />



<img width="1109" height="790" alt="image" src="https://github.com/user-attachments/assets/8be4c833-3ae5-4701-9591-89a368e93e23" />



## 🚀 Estructura del Repositorio

* `index.html`: Aplicación web completa del videojuego (HTML5 Canvas, motores de física, renderizado y audio `Tone.js`).
* `lambda_function.py`: Código de la función serverless ejecutada en AWS Lambda conectada a DynamoDB y Bedrock.
* `README.md`: Documentación técnica y diagrama de arquitectura.

## Creador - Alexander Gonzalez Solorzano
