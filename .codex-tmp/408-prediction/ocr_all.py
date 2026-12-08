import subprocess,concurrent.futures,time,os
from pathlib import Path
os.environ["VISION_CONFIG_PATH"]=str(Path(".codex-tmp/408-prediction/vision-temp-config.json").resolve())
from pathlib import Path
out=Path('.codex-tmp/408-prediction')
skill='C:/Users/kkkkkk/.agents/skills/vision-support/scripts/vision.mjs'
def run(start):
 end=min(start+2,42)
 target=out/f'ocr-{start:02}-{end:02}.txt'
 if target.exists() and target.stat().st_size>200: return
 prompt=f"""仅进行图片文字识别和图表转写，不要解题、推理、评价或补写。输入是同一份408复习资料的连续PDF第{start}—{end}页，按图片顺序逐页输出，以“## PDF第N页”标记。请尽量完整转写每页所有正文、截图内知识点、题干、选项、标注答案及原文解析，忽略页眉页脚和广告。数学式用LaTeX；代码保留；表格转Markdown；树、图、流程图用节点/边/箭头关系清楚描述；网络拓扑写出每条连接及IP、接口等标注。图片内题目不可省略，不要只概括主题。看不清的文字写[不清晰]，不根据常识猜写。"""
 args=['node',skill,*[str(out/f'page-{i:02}.png') for i in range(start,end+1)],prompt]
 for attempt in range(3):
  try:
   p=subprocess.run(args,capture_output=True,encoding='utf-8',timeout=300)
   (out/f'ocr-{start:02}-{end:02}.log').write_text(p.stderr,encoding='utf-8')
   if p.returncode==0 and len(p.stdout)>100:
    target.write_text(p.stdout,encoding='utf-8');print(f'DONE {start}-{end} {len(p.stdout)}',flush=True);return
  except Exception as e: print(f'ERROR {start} {e}',flush=True)
  time.sleep(2)
 print(f'FAILED {start}-{end}',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,range(1,43,3)))
