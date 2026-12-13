import json
import os
import time
import uuid
import boto3
from decimal import Decimal

# Inicializar clientes de AWS (DynamoDB y Amazon Bedrock)
dynamodb = boto3.resource('dynamodb')
TABLE_NAME = os.environ.get('DYNAMODB_TABLE', 'CloudContraScores')
table = dynamodb.Table(TABLE_NAME)

# Cliente opcional de Bedrock para generar reportes tácticos de misión
bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')


class DecimalEncoder(json.JSONEncoder):
    """Convierte objetos Decimal de DynamoDB a enteros/flotantes JSON válidos."""
    def default(self, obj):
        if isinstance(obj, Decimal):
            return int(obj) if obj % 1 == 0 else float(obj)
        return super(DecimalEncoder, self).default(obj)


def build_response(status_code, body):
    """Construye respuesta HTTP con cabeceras CORS habilitadas para el navegador."""
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'OPTIONS,GET,POST'
        },
        'body': json.dumps(body, cls=DecimalEncoder)
    }


def generate_bedrock_briefing(player_name, score, level_reached):
    """Invoca Amazon Bedrock (Titan/Claude) para crear un mensaje corto de misión."""
    try:
        prompt = (
            f"Eres una IA táctica en un videojuego arcade retro sobre AWS. "
            f"El jugador {player_name} obtuvo {score} puntos y llegó al nivel {level_reached}. "
            f"Escribe una felicitación épica de máximo 15 palabras en español."
        )
        payload = {
            "inputText": prompt,
            "textGenerationConfig": {
                "maxTokenCount": 60,
                "temperature": 0.7
            }
        }
        response = bedrock.invoke_model(
            modelId="amazon.titan-text-express-v1",
            contentType="application/json",
            accept="application/json",
            body=json.dumps(payload)
        )
        result = json.loads(response['body'].read())
        return result['results'][0]['outputText'].strip()
    except Exception:
        return f"¡Despliegue exitoso en la nube, Comandante {player_name}!"


def lambda_handler(event, context):
    """Punto de entrada principal de AWS Lambda conectado a API Gateway."""
    http_method = event.get('httpMethod') or event.get('requestContext', {}).get('http', {}).get('method', 'GET')

    if http_method == 'OPTIONS':
        return build_response(200, {'message': 'CORS OK'})

    try:
        if http_method == 'GET':
            # Obtener los mejores puntajes almacenados en Amazon DynamoDB
            response = table.scan(Limit=50)
            items = response.get('Items', [])
            sorted_scores = sorted(items, key=lambda x: int(x.get('score', 0)), reverse=True)[:10]
            return build_response(200, sorted_scores)

        elif http_method == 'POST':
            body = json.loads(event.get('body') or '{}')
            player_name = str(body.get('name', 'DEV_ANON'))[:12].upper()
            score = int(body.get('score', 0))
            service = str(body.get('service', 'Lambda'))
            level_reached = int(body.get('levelReached', 1))

            item = {
                'id': str(uuid.uuid4()),
                'name': player_name,
                'score': score,
                'service': service,
                'levelReached': level_reached,
                'timestamp': int(time.time())
            }

            # Guardar puntaje en DynamoDB
            table.put_item(Item=item)

            # Generar mensaje táctico con Amazon Bedrock
            ai_briefing = generate_bedrock_briefing(player_name, score, level_reached)
            item['briefing'] = ai_briefing

            return build_response(201, item)

        return build_response(405, {'error': 'Método HTTP no soportado'})

    except Exception as e:
        return build_response(500, {'error': str(e)})