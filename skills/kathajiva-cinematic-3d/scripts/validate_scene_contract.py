#!/usr/bin/env python3
"""Verify a reusable storyboard/asset contract. This catches planning omissions,
not aesthetic quality. A human must inspect evidence from actual rendered video.
"""
import argparse,json,sys
from pathlib import Path
DIMS={'character_acting','physical_interaction','environment_camera_lighting'}
def nonempty(x):return isinstance(x,str) and bool(x.strip())
def check(d):
 errors=[];warnings=[]
 stage=d.get('stage')
 if stage not in ('plan','production'):errors.append('stage must be plan or production')
 production=stage=='production'
 target=d.get('target',{});fps=target.get('fps');seconds=target.get('duration_seconds')
 if not isinstance(fps,int) or fps<=0 or not isinstance(seconds,(float,int)) or seconds<=0:return ['invalid target fps/duration'],warnings
 if abs(seconds*fps-round(seconds*fps))>.0001:errors.append('duration must fall on a frame boundary')
 if not isinstance(target.get('budget_rp'),(int,float)) or target['budget_rp']<0:errors.append('budget missing')
 pipe=d.get('pipeline',{})
 if production:
  for key in ('renderer_availability_verified','native_render_verified','proof_user_approved'):
   if pipe.get(key) is not True:errors.append('production gate: '+key+' not verified')
  if not nonempty(pipe.get('renderer_or_generation_model')):errors.append('actual renderer/model missing')
  cost=pipe.get('cost_verified_rp')
  if not isinstance(cost,(int,float)) or cost<0 or cost>target.get('budget_rp',0):errors.append('cost unknown or over approved budget')
  if not pipe.get('lookdev_reference_files'):errors.append('approved lookdev evidence missing')
 def ids(key):
  arr=d.get(key,[]);idx={}
  for item in arr:
   id=item.get('id')
   if not nonempty(id) or id in idx:errors.append(f'{key}: missing or duplicate id {id}')
   else:idx[id]=item
  return idx
 cast=ids('cast');assets=ids('assets');env=ids('environments')
 total=0
 for id,a in assets.items():
  if not nonempty(a.get('source_or_script')) or not nonempty(a.get('license')):errors.append(f'{id}: asset source/license missing')
  cost=a.get('cost_rp')
  if not isinstance(cost,(int,float)) or cost<0:errors.append(f'{id}: cost missing')
  else:total+=cost
  if production and a.get('quality_review')!='approved':errors.append(f'{id}: asset look review not approved')
 if total>target.get('budget_rp',0):errors.append('asset cost exceeds approved budget')
 for id,c in cast.items():
  if c.get('rig_master_asset_id') not in assets:errors.append(f'{id}: unknown master rig')
  if not nonempty(c.get('identity')):errors.append(f'{id}: identity missing')
  if production and not c.get('turnaround_files'):errors.append(f'{id}: turnaround evidence missing')
  if not c.get('facial_controls') or not c.get('body_controls'):errors.append(f'{id}: acting controls unspecified')
 for id,e in env.items():
  if e.get('asset_id') not in assets:errors.append(f'{id}: unknown environment asset')
  for k in ('story_role','foreground','midground','background','lighting','environment_motion'):
   if not nonempty(e.get(k)):errors.append(f'{id}: missing {k}')
  if not e.get('material_palette'):errors.append(f'{id}: no scene materials')
 coverage=set()
 for p in d.get('proofs',[]):
  if p.get('story_specific') is not True:errors.append('proof must use story-specific action')
  coverage.update(p.get('dimensions',[]))
  if production:
   if p.get('status')!='approved' or not p.get('video_file') or len(p.get('observed_frames',[]))<3:errors.append(f"{p.get('id')}: real video proof/visual evidence/approval missing")
   for k in ('native_width','native_height','fps'):
    if not isinstance(p.get(k),int) or p[k]<=0:errors.append(f"{p.get('id')}: invalid {k}")
 if not DIMS<=coverage:errors.append('proof coverage incomplete: '+', '.join(sorted(DIMS-coverage)))
 cursor=0;shots=ids('shots');beats=set();prev=None
 if not shots:errors.append('no shots')
 for id,s in shots.items():
  a,b=s.get('start_frame'),s.get('end_frame')
  if not isinstance(a,int) or not isinstance(b,int) or b<=a:errors.append(f'{id}: invalid frame range');continue
  if a!=cursor:errors.append(f'{id}: frame gap/overlap {cursor} -> {a}')
  cursor=b
  if (b-a)/fps>9:warnings.append(f'{id}: long hold, must be justified by storytelling')
  if s.get('environment_id') not in env:errors.append(f'{id}: unknown environment')
  if set(s.get('on_screen_cast_ids',[]))-set(cast):errors.append(f'{id}: unknown cast')
  if set(s.get('hero_asset_ids',[]))-set(assets):errors.append(f'{id}: unknown asset')
  for k in ('narrative_beat_id','cue_or_intent','action','actor_performance','camera','lighting','continuity_in','continuity_out'):
   if not nonempty(s.get(k)):errors.append(f'{id}: missing {k}')
  if not s.get('on_screen_cast_ids'):
   if not nonempty(s.get('intentional_repeat_reason')):warnings.append(f'{id}: no visible lead/cast; justify story-relevant establishing/insert')
  if (s.get('narrative_beat_id') in beats or (prev and s.get('action')==prev.get('action'))) and not nonempty(s.get('intentional_repeat_reason')):warnings.append(f'{id}: repeated beat/action without reason')
  beats.add(s.get('narrative_beat_id'));prev=s
  physical=s.get('physical_interaction',{})
  if physical.get('required'):
   for k in ('actor_or_object','contact_target','expected_effect'):
    if not nonempty(physical.get(k)):errors.append(f'{id}: interaction missing {k}')
  if production and s.get('review_status')!='approved':errors.append(f'{id}: shot visual review not approved')
 if cursor!=round(seconds*fps):errors.append('last frame does not equal requested duration')
 return errors,warnings
def main():
 p=argparse.ArgumentParser();p.add_argument('contract',type=Path);a=p.parse_args()
 try:e,w=check(json.loads(a.contract.read_text()))
 except (ValueError,KeyError,TypeError,OSError) as ex:print('Invalid contract:',ex);return 2
 for x in w:print('REVIEW:',x)
 for x in e:print('BLOCK:',x)
 print('Contract incomplete' if e else 'Contract structurally valid; visual quality still requires actual proof and manual review.')
 return int(bool(e))
if __name__=='__main__':sys.exit(main())
