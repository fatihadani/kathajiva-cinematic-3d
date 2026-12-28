#!/usr/bin/env python3
"""Analyze only visual stream of an authorized LOCAL reference clip.
Extract timestamped frame samples and candidate hard cuts, without extracting audio
or copying media into a public repository. Human visual/motion review is required.
"""
import argparse,json,subprocess,re,math,sys
from pathlib import Path
def call(cmd):return subprocess.check_output(cmd,text=True)
def main():
 p=argparse.ArgumentParser();p.add_argument('video',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--step',type=float,default=.75);p.add_argument('--max-samples',type=int,default=40);p.add_argument('--threshold',type=float,default=.28);a=p.parse_args()
 if a.step<=0 or a.max_samples<3 or not 0<a.threshold<1:print('Invalid sample/threshold');return 2
 a.out.mkdir(parents=True,exist_ok=True)
 # Read video stream only; no audio extraction or audio analysis.
 info=json.loads(call(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-show_format','-of','json',str(a.video)]))
 if not info.get('streams'):print('No video stream');return 2
 s=info['streams'][0];duration=float(s.get('duration') or info['format']['duration'])
 if duration<=0:raise ValueError('invalid duration')
 step=max(a.step,duration/a.max_samples);times=[];t=0.
 while t<duration-.025 and len(times)<a.max_samples:
  times.append(round(t,3));t+=step
 samples=[]
 for i,t in enumerate(times):
  f=a.out/f'{i+1:03d}-{t:.3f}s.jpg'
  subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(a.video),'-map','0:v:0','-an','-frames:v','1','-vf','scale=640:640:force_original_aspect_ratio=decrease:force_divisible_by=2','-q:v','3',str(f)],check=True)
  if f.is_file():samples.append({'time_s':t,'image':f.name})
 proc=subprocess.run(['ffmpeg','-hide_banner','-i',str(a.video),'-map','0:v:0','-an','-vf',f"select='gt(scene,{a.threshold})',showinfo",'-f','null','-'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True,check=True)
 cuts=[float(x) for x in re.findall(r'pts_time:([0-9.]+)',proc.stderr) if float(x)>0]
 report={'duration_seconds':duration,'source_width':s['width'],'source_height':s['height'],'source_fps':s.get('r_frame_rate'),'candidate_cuts_seconds':cuts,'samples':samples,'limits':['Candidate cuts need visual confirmation; fades/fast action can be false positives.','Video stream only, no music or audio extracted.','No claim of creator software, reference equality or visual quality from automatic metrics.','Reference files are for private inspection only; never publish without authorization.']}
 (a.out/'reference-audit.json').write_text(json.dumps(report,indent=2))
 print(json.dumps({k:v for k,v in report.items() if k!='samples'},indent=2));print('Sample frames:',len(samples))
 return 0
if __name__=='__main__':sys.exit(main())
