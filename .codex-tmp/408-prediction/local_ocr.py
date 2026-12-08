from pathlib import Path
import json,time
from rapidocr_onnxruntime import RapidOCR
out=Path('.codex-tmp/408-prediction')
engine=RapidOCR(intra_op_num_threads=4,inter_op_num_threads=2)
for i in range(1,43):
 target=out/f'local-{i:02}.json'
 if target.exists():continue
 result,times=engine(str(out/f'page-{i:02}.png'))
 rows=[{'box':r[0],'text':r[1],'confidence':r[2]} for r in (result or [])]
 target.write_text(json.dumps(rows,ensure_ascii=False),encoding='utf-8')
 (out/f'local-{i:02}.txt').write_text('\n'.join(r['text'] for r in rows),encoding='utf-8')
 print(i,len(rows),flush=True)
