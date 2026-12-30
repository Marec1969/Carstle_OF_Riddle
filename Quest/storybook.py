"""Generate native caption ranges from the approved German dialogue."""
from pathlib import Path
import re, textwrap
root=Path(__file__).resolve().parent
book=(root.parent/'Storybook.md').read_text(encoding='utf-8-sig')
section=book.split('## Vor der Burg',1)[1].split('### Rätsel 9 ·',1)[0]
quotes=re.findall('»([^«]+)«',section)
roles=["Finn","Emma","Emma","Finn","Torwärter","Torwärter","Emma","Torwärter","Torwärter","Torwärter","Torwärter","Konrad","Konrad","Konrad","Zuruf","Brief","Torwärter","Lina","Lina","Adelheid","Zuruf","Einladung","Mortimer","Hörrohr","Mortimer","Schild","Hörrohr","Mortimer","Hörrohr","Geständnis","Finn","Finn","Finn","Emma","Emma","Emma","Zeichen"]
names=["Intro","PullAgain","Stay","Answer","Cans","Thief","NeedPole","Again","Dented","Lady","Warning","CountDinner","Clock","CountGuest","CallGuest","Letter","Bread","Reply","Swallow","Sheets","Flag","Invitation","Woof","Whisper","Listen","Sign","Dictate","Protocol","AgainDictate","Confession","Basket","Horse","Legs","Lung","Work","Apple","Signal"]
starts=["Kommt, l","Zieht no","Bleibt m","Hatten w","Finger w","Und du l","Finn, wi","Schon wi","Jetzt ha","Die Herr","Wenn sie","Zwanzig ","An der U","Wer spei","Habt Ihr","Lina, wo","Wo bleib","Mir geht","Die stec","Und wenn","Frau Bar","Man hat ","Seit sie","Mortimer","Nach sie","Brutus, ","Du musst","Brutus, ","Mortimer","Ich hatt","Dem Pfer","Das Pfer","Wem gehö","Jetzt fe","Erst die","Dann der","Holt mic"]
assert len(quotes)==len(names)==len(roles) and all(t.startswith(a) for t,a in zip(quotes,starts)), 'Review the Storybook event mapping before building'
base=146
pages=[]
spans=[]
for speaker,line in zip(roles,quotes):
    start=base+len(pages)
    chunks=textwrap.wrap(line,width=47,break_long_words=False,break_on_hyphens=False)
    assert ' '.join(chunks)==line
    for part in chunks:pages.append(speaker+'   '+part)
    spans.append((start,len(chunks)))
if __name__=='__main__':
    header='// Generated from Storybook.md by storybook.py\n'
    header+='enum Cue {'+', '.join(names)+', CueCount};\n'
    from inventory import items,labels
    header+='static constexpr int bagBase='+str(base+len(pages))+';\n'
    header+='static constexpr int pageCount='+str(base+len(pages)+len(labels))+';\n'
    (root/'bag_ids.inc').write_text('enum Item {'+','.join(id for id,_ in items)+',Count};\n',encoding='ascii')
    header+='inline static constexpr int ranges[][2]={'+','.join('{%d,%d}'%r for r in spans)+'};\n'
    header+='inline static constexpr float seconds[]={'+','.join('%.2ff'%max(2.1,len(p.split('   ')[1])*.081+.72) for p in pages)+'};\n'
    (root/'story_ranges.inc').write_text(header,encoding='ascii')
