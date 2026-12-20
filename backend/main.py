from fastapi import FastAPI

app = FastAPI(title='Ziganoryx Studio', version='0.1.0')

@app.get('/health')
def health():
    return {'status': 'ok', 'version': '0.1.0'}

@app.get('/modules')
def modules():
    return [{'id': name, 'status': 'planned'} for name in ['image', 'motion', 'canvas', 'voice', 'creator', 'library']]
