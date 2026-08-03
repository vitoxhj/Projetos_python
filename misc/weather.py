import requests
import os
api_key = 'd9e00f1de2e84803b94191820260308'
link_api = 'http://api.weatherapi.com/v1/current.json'

parametros = {
    "key": api_key,
    "q": 'Recife',
    "lang": 'pt'
}

response = requests.get(link_api, params=parametros)

os.system('cls')
print('VER O TEMPO NA SUA CIDADE')
if response.status_code == 200:
    dados_req = response.json()
    #Todos dados
    #print(dados_req)

    #Dados informados
    print(f'Cidade: {dados_req['location']['name']}')
    print(f'Região: {dados_req['location']['region']}')
    print(f'Temperatura: {dados_req['current']['temp_c']}°C')
    print(f'Umidade: {dados_req['current']['humidity']}')
else:
    print('Error!')