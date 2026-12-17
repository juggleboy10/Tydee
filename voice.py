"""Optional build-time voice generation. Run from project root."""
import json, os, wave, base64, sys
from pathlib import Path
from websockets.sync.client import connect
folder=Path('app/src/main/assets/voice')
folder.mkdir(exist_ok=True)
for line in json.loads(Path('lines.json').read_text(encoding='utf8')):
    h=0
    for c in line:
        h=(31*h+ord(c))&0xffffffff
    path=folder/f'{h:x}.wav'
    if path.exists(): continue
    model=os.getenv('VOICE_MODEL','gpt-realtime-2.1-mini')
    with connect('wss://api.openai.com/v1/realtime?model='+model,additional_headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY']}) as ws:
        ws.send(json.dumps({'type':'response.create','response':{
            'output_modalities':['audio'],
            'instructions':'Read only the supplied script verbatim. Sound like a warm, kind friend with a soft, natural Southern US accent. Speak gently and slowly with little pauses. No caricature or added words.',
            'input':[{'type':'message','role':'user','content':[{'type':'input_text','text':line}]}]}}))
        pcm=bytearray()
        while True:
            event=json.loads(ws.recv(timeout=60))
            if event['type']=='error': raise RuntimeError(event['error'])
            if event['type']=='response.output_audio.delta': pcm.extend(base64.b64decode(event['delta']))
            if event['type']=='response.done':
                if event['response']['status']!='completed' or not pcm: raise RuntimeError(event)
                break
    with wave.open(str(path),'wb') as f:
        f.setparams((1,2,24000,0,'NONE','NONE'))
        f.writeframes(pcm)
    print(path,line)
    if '--sample' in sys.argv: break
