from pathlib import Path
import requests,base64,json,concurrent.futures,urllib.request,time
out=Path('.codex-tmp/408-prediction')
cfg=json.loads((out/'vision-temp-config.json').read_text(encoding='utf-8'))
m=cfg['models'][0]
def run(start):
 end=min(start+2,42); target=out/f'vision-{start:02}-{end:02}.txt'
 if target.exists():return
 content=[{'type':'text','text':f'Only OCR, no reasoning or solving. These are consecutive pages {start} to {end} of Chinese CS exam notes. For each page use heading PDF第N页. Transcribe ALL knowledge points, ALL question stems and options, answers and explanations already printed. Transcribe matrices, code, IP addresses carefully. Describe diagrams by nodes, edges, pointers, labels. Ignore watermarks and advertising. Mark unreadable symbols explicitly. Do not invent missing content. Output Chinese.'}]
 for i in range(start,end+1):
  content.append({'type':'image_url','image_url':{'url':'data:image/png;base64,'+base64.b64encode((out/f'page-{i:02}.png').read_bytes()).decode()}})
 for attempt in range(2):
  try:
   r=requests.post(m['baseUrl'].rstrip('/')+'/chat/completions',headers={'Authorization':'Bearer '+m['apiKey']},json={'model':m['model'],'messages':[{'role':'user','content':content}],'max_tokens':15000,'temperature':0},proxies=urllib.request.getproxies(),timeout=180)
   r.raise_for_status();data=r.json();text=data['choices'][0]['message']['content']
   target.write_text(text,encoding='utf-8');print(f'DONE {start}-{end} {len(text)}',flush=True);return
  except Exception as e: print(f'ERROR {start}-{end}: {str(e)[:250]}',flush=True)
 print(f'FAILED {start}-{end}',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(run,range(1,43,3)))
