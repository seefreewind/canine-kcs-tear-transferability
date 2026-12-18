"""Rendered text/obstacle collision checks, measured by get_window_extent."""
import itertools,json
from matplotlib.transforms import Bbox
from matplotlib.text import Text,Annotation
RESULTS={}
def tag(t,group):t.set_gid(group);return t
def audit(fig,name):
 renderer=fig.canvas.get_renderer();groups={};checks=[];conflicts=[]
 def bbox(t):
  # Annotation.get_window_extent includes its callout arrow; check glyph bounds.
  return Text.get_window_extent(t,renderer)if isinstance(t,Annotation)else t.get_window_extent(renderer)
 for ax in fig.axes:
  texts=list(ax.texts)+list(ax.get_xticklabels())+list(ax.get_yticklabels())
  for t in texts:
   if t.get_gid():groups.setdefault(t.get_gid(),[]).append(t)
 def test(a,b,kind):
  checks.append(kind)
  if a.overlaps(b):conflicts.append(kind)
 boxes={g:[{'text':t.get_text(),'bbox':list(bbox(t).bounds)}for t in ts]for g,ts in groups.items()}
 for g,ts in groups.items():
  for a,b in itertools.combinations(ts,2):test(bbox(a),bbox(b),g+': '+a.get_text()+' / '+b.get_text())
 if 'F2C' in groups:
  ax=fig.axes[-1]
  for t in groups['F2C']:
   bb=bbox(t)
   for col in ax.collections:
    for pt in col.get_offsets():
     x,y=ax.transData.transform(pt);test(bb,Bbox.from_extents(x-5,y-5,x+5,y+5),'F2C label/marker: '+t.get_text())
   y=ax.transData.transform((0,.05))[1];test(bb,Bbox.from_extents(ax.bbox.x0,y-.5,ax.bbox.x1,y+.5),'F2C label/q=.05: '+t.get_text())
 if 'F3_groups' in groups:
  for t in groups['F3_groups']:
   for ax in fig.axes[:2]:test(bbox(t),ax.bbox,'F3 group/Panel A: '+t.get_text())
 if 'F3_proxy' in groups:
  ax=fig.axes[1]
  for t in groups['F3_proxy']:
   bb=bbox(t)
   for line in ax.lines:
    path=line.get_path().transformed(line.get_transform())
    if path.intersects_bbox(bb,filled=False):conflicts.append('F3 text/curve: '+t.get_text())
    checks.append('F3 text/curve: '+t.get_text())
 result={'checks':len(checks),'overlap_count':len(conflicts),'conflicts':conflicts,'boxes':boxes,'method':'Matplotlib renderer get_window_extent; text/text and explicit curve, marker, reference-line, and panel obstacles; display pixels at construction DPI'}
 RESULTS[name]=result
 assert not conflicts,json.dumps(conflicts,ensure_ascii=False)
 return result
