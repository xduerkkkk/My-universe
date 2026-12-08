from pathlib import Path
import fitz,json
from rapidocr_onnxruntime import RapidOCR
out=Path('.codex-tmp/408-prediction');imgs=out/'original-images';imgs.mkdir(exist_ok=True)
doc=fitz.open(next(Path('D:/b/WeChat Files/wxid_56m48egzt30k22/FileStorage/File/2026-12').glob('27 408*.pdf')))
engine=RapidOCR(intra_op_num_threads=4,inter_op_num_threads=2)
for i in [2,3,4,5,6,7,8,10,11,12,14,15,16,25,33,35]:
 texts=[]
 for j,im in enumerate(doc[i-1].get_images(full=True)):
  data=doc.extract_image(im[0])
  if data['width']==341 and data['height']==341:continue
  p=imgs/f'p{i:02}-{j}.{data["ext"]}';p.write_bytes(data['image'])
  result,times=engine(str(p))
  texts.append('IMAGE '+str(j)+'\n'+'\n'.join(r[1] for r in (result or [])))
  (imgs/f'p{i:02}-{j}.json').write_text(json.dumps(result,ensure_ascii=False),encoding='utf-8')
 (out/f'native-{i:02}.txt').write_text('\n\n'.join(texts),encoding='utf-8');print(i,flush=True)
