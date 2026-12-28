#!/usr/bin/env python3
"""Check completeness of visual review evidence and actual video metadata.
A human/agent supplies observed scores; this does not automatically judge art,
authenticate reference claims, or prove the user approved a style.
"""
import argparse,json,subprocess,sys
from pathlib import Path
KEYS=('character','acting','interaction','environment','materials_lighting','camera','narrative_visual','captions_finish')
def check(data,video=None):
 e=[];w=[];render=data.get('render',{});stage=data.get('stage')
 if stage not in ('proof','production'):e.append('stage must be proof or production')
 if not render.get('renderer'):e.append('Renderer missing')
 ref=data.get('reference',{})
 if not ref.get('frames_inspected'):w.append('Reference not visually inspected; cannot claim visual equivalence')
 if not ref.get('motion_observed'):w.append('Reference motion not verified')
 if ((not ref.get('frames_inspected')) or (not ref.get('motion_observed'))) and not ref.get('comparison_limit'):e.append('Missing reference limitation')
 if not render.get('tested_motion'):e.append('Actual rendered motion not reviewed')
 if stage=='production':
  if not render.get('user_approved_look'):e.append('No user-approved look after the proof')
  if (render.get('native_width'),render.get('native_height'),render.get('fps'))!=(1080,1920,30):e.append('Production requires native 1080x1920 at 30 FPS unless user explicitly overrides in separate documented workflow')
  if render.get('upscaled') is not False:e.append('Upscaled or unknown source resolution cannot be native production')
 elif not render.get('proof_label'):e.append('Proof must be labeled')
 reviews=data.get('reviews',{})
 for k in KEYS:
  r=reviews.get(k,{})
  if not isinstance(r.get('score'),int) or not 1<=r['score']<=5:e.append(f'{k}: missing review score 1..5')
  elif stage=='production' and r['score']<4:e.append(f'{k}: below production gate')
  if not str(r.get('evidence','')).strip():e.append(f'{k}: missing observed evidence')
 if len(data.get('observed_frames_or_cues',[]))<3:e.append('Require at least 3 observed frames/contact/reaction cues')
 if stage=='production' and not video:e.append('Final video required')
 if video:
  try:
   result=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)]))
   stream=next(x for x in result['streams'] if x['codec_type']=='video')
   if (stream['width'],stream['height'])!=(render.get('native_width'),render.get('native_height')):e.append('Video dimensions differ from declared native output')
   num,den=map(int,stream['r_frame_rate'].split('/'))
   if abs(num/den-render.get('fps',0))>.01:e.append('Video frame rate differs from declaration')
   if abs(float(result['format']['duration'])-float(render.get('duration_seconds',0)))> .1:e.append('Video duration differs from declaration')
   if stage=='production' and not any(x['codec_type']=='audio' for x in result['streams']):e.append('Production video has no audio')
   subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(video),'-f','null','-'],check=True)
  except (subprocess.CalledProcessError,ValueError,KeyError,StopIteration,OSError,TypeError) as exc:e.append('Video verification failed: '+str(exc))
 return e,w
def main():
 p=argparse.ArgumentParser();p.add_argument('qc',type=Path);p.add_argument('--video',type=Path);a=p.parse_args()
 try:e,w=check(json.loads(a.qc.read_text()),a.video)
 except (OSError,ValueError,TypeError):print('Invalid QC JSON');return 2
 for s in w:print('WARNING:',s)
 for s in e:print('BLOCK:',s)
 print(('EVIDENCE INCOMPLETE' if e else 'EVIDENCE RECORDED')+' — not an automatic visual quality score or claim of reference match')
 return int(bool(e))
if __name__=='__main__':sys.exit(main())
