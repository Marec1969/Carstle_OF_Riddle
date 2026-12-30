"""Trace regular gameplay. Do not count text present only in packaged assets."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Quest'))
import storybook as book
exec(open(__file__.replace('story_test','phase03_test'),encoding='utf-8-sig').read().replace("replace('phase03_test'","replace('story_test'").split('with tempfile.TemporaryDirectory()')[0])
trace=[]
first=[]
bank=[]
tickStory=step
def step(*args,**kwargs):
    r=tickStory(*args,**kwargs)
    if s[496]>.99 and s[500] and 3.8<s[2]<4.0 and abs(s[0])<.03 and not getattr(step,'observe',False):
        step.observe=True
        wait(680)
    page=game.visibleCaption()
    if book.base<=page<book.base+len(book.pages) and (not trace or trace[-1]!=page):trace.append(page)
    if s[8] in (1,2) and s[7]==2 and s[0]<-1:bank.append((s[18],s[19]))
    if s[8]==0 and s[7]==2 and s[2]>25:
        first.append((s[13],s[17]))
    return r
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
    run()
    print('Story pages',trace)
    print('Finn z',first[0],min(first,key=lambda x:x[1]))
    print('Emma on bank',min(bank))
    assert min(bank)[0]<-2.4
    assert min(x[1] for x in first)<17.5
    assert trace==list(range(book.spans[1][0],book.spans[11][0]))
    for i in range(1,11):
        start,n=book.spans[i]
        assert all(q in trace for q in range(start,start+n)),(book.names[i],trace)
    print('Story 1-4: Finn walks, every scripted dialogue page reached in play.')
if preview:preview['g'].terminate()
