"""One source for the native subtitle strips and preview strings."""
from PIL import Image,ImageDraw,ImageFont
lines=[
"Emma   „Zieht noch mal. Da drüben zuckt etwas.“",
"Der Stein liegt gut in der Hand.",
"Daneben. Am Ufer liegen noch Steine.",
"Emma   „Jetzt hängt das Seil durch!“",
"Finn   „Allein verkantet das Ding.“",
"Emma   „Bleibt mal da.“     Finn   „Hatten wir vor.“",
"Das Pferd schnuppert an der leeren Hand.",
"Der Ast biegt sich herunter.",
"„Emma, komm ans Gatter!“",
"Emma   „Na, du Apfeldieb?“",
"Die Pferdenase folgt dem Apfel zur Seitenpforte.",
"Torwärter   „Schon wieder!“",
"Torwärter   „Finger weg von meinen Dosen!“",
"Torwärter   „So. Der Riegel ist wieder vor.“",
"Torwärter   „Jetzt auch noch der Eimer!“",
"Emma   „Sie läuft zurück!“",
"Emma   „Die Sperre hält.“",
"Finn   „Jetzt sind wir alle drei hier.“",
"„Emma muss näher ans Gatter kommen.“",
"Das Pferd ist zurückgeblieben.",
"Torwärter   „Lass den Riegel in Ruhe, Apfeldieb!“",
"Etwas Schweres schlägt gegen das Blech.",
"In der Dose raschelt es.",
"Emma   „Ein eiserner Schlüssel.“",
"Ein Schlüsselbund klirrt in der Nähe.",
"Adelheid   „He! Ihr da!“",
"Adelheid   „Wo stecken sie denn?“",
"Adelheid   „Raus mit euch! Und die Tür von außen zumachen!“",
"Adelheid   „Bringt beim nächsten Mal wenigstens die Post mit!“",
"Brutus knurrt vor dem Durchgang.",
"Torwärter   „Wo ist das Wappen auf dem Brot?“",
"Torwärter   „Das Siegel stimmt.“",
]
lines+=['Konrad   „Neunzehn, zwanzig … Wer speist denn hier ohne Stuhl?“', 'Zwei kurze Schläge. Eine Pause. Dann ein langer Kratzer.', '„Frau Baronin! Am Gästezimmer weht schon wieder die weiße Fahne!“', 'Der Fächer im Porträt schwenkt zur Seite.', 'Die Platten federn zurück.', 'Hinter dem Gemüse ist es still. Die Tischschublade klemmt.', 'Zwei Schläge zurück. Lina antwortet mit ihrem Baumhauszeichen!', 'Ohne die schweren Kisten rollt das Regal zur Seite.', 'Der Pflücker zieht die Schlaufe herunter. Ein rotgoldenes Stück fehlt.', 'Die Vorhangkordel hält. Unter den Krümeln ist eine Feder gezeichnet.', 'Am Seil hängen rotgoldene Fasern wie am Vorhang im Ballsaal.', 'Torwärter   „Wo bleibt denn das Brot für die Gefangene?“', 'Im Staub auf dem Brett ist eine Schreibfeder zu sehen.', 'Unter der Tonschale liegt der Brotstempel der Burg.', 'Nur ein gestempeltes Brot mit Brief und Kohle darf hinunter.', 'Lina   „Sucht die Frau, die rückwärts tanzt!“ Im Brief steckt eine Messingschwalbe.', 'Ein scharfes Küchenmesser.', 'Ein kleines Holzbrett und ein frisch gebackenes Brötchen.', 'Das Wappen sitzt im Teig.', 'Der Laib muss noch abkühlen.', 'Die Unterseite lässt sich mit einem Messer öffnen.', 'Der Boden ist ausgeschnitten.', 'Im Brot ist jetzt Platz für einen Brief.', 'Der Brief liegt im Brot.', 'Womit soll Lina antworten? In der Schmiede gibt es Zeichenkohle.', 'Die Kohle liegt beim Brief.', 'Der Boden passt wieder. Das Wappen ist unversehrt.', 'Ein Stück Zeichenkohle aus dem Trog.', 'Ein einzelner Becher vom unteren Brett.', '„Habt Ihr den Platz am Kamin mitgezählt?“', 'Konrad   „Zwanzig Gäste und einundzwanzig Abendessen?“', 'Mit Feder und Tinte schreiben wir „Lina, wo ist der Eingang?“', 'Die Wärme am Kamin macht das Wachs weich.', 'Die Henkel öffnen sich. Messinghülse mit zwei Zapfen für den Sekretär!', 'Ein weißes Laken aus dem Schrank.', 'Der Fensterflügel hält die weiße Fahne fest.', 'Zwei Pokale sind leer. Am dritten sitzt Wachs im Gelenk.', 'Der Krug ist mit Wasser gefüllt.', 'Hinter dem Vorhang warten wir, bis Adelheid den Riegel öffnet.', 'Adelheid prüft die Kleider. Ihr Schlüssel passt zum Riegel.', 'Der Riegel rastet ein. Ein Messingfuß fällt ab.', 'Zwei Kleider mit Schwalben. Die Säume passen über die Hocker.', 'Zwei Goldfäden und eine halbe Windrose. Die Spur endet an der Naht.', 'Die Schleifen sind gelöst. Beide Streifen ergeben einen Tanzplan.', 'Auf den Samthockern lassen sich zwei Säume vergleichen.', 'Im Spiegel sieht man ein zweites Band am Rücken des Kleids.', 'Vom Stern zum beschädigten Kamin. Links, vor, vor, rechts.', 'Die Stickerei ist spiegelverkehrt.', 'Das 21. Gedeck. Konrad sollte noch einmal nachzählen.', 'Abdrücke eines Brettes und eines Bechers. Dazu fehlt ein Brötchen.', 'Einladung mit Siegel. Schwalbe gegenüber, Schwert zum Kamin, Axt zur Tür.', 'Die Tänzerin verbirgt ihr Gesicht. Ihr Kamin hat eine beschädigte Ecke.', 'Eine rotgoldene Vorhangkordel.', 'In den Marmor passen eine Schwalbe und ein viereckiger Fuß.', 'Am Trichter ist ein Ohr eingeritzt. Im Rohr blubbert es.', 'Der Knebel zeigt zum Mund. „Mortimer!“ – „Sag noch etwas!“', 'Mortimer   „Brutus, Protokoll!“', 'Mortimer schreibt. Brutus hält die Seiten fest.', 'Am Kessel endet ein Rohr. Der Hund hört nur auf Mortimer.', 'Brutus knurrt.', 'Dieser Pokal ist schon bei uns.', 'Silberner Fuß mit drei Löwenpranken.', 'Eine Schwalbe bildet den Griff.', 'Gold mit verschlungenen Henkeln.', 'Der Fuß passt nicht in diesen Abdruck.', 'Drei Stifte sinken ein. Auf der Klappe ist ein Krug eingraviert.', 'Der Stift unter dem Pokal sinkt ein.', 'Der Wasserspiegel sinkt. Der Tisch bleibt trocken.', 'Das Wasser bleibt im Kelch.', 'Es gluckert im Fuß. Im Henkel rasselt etwas.', 'Ein Wasserkrug ist auf dem Waschtisch im Gästezimmer.', 'Das Siegel passt unter den Teller der Gastgeberin. Drei Stifte erscheinen.', 'Die einzige Schwalbe. Unter dem Teller ist eine Vertiefung.', 'Ein eingebranntes Schwert.', 'Eine eingebrannte Axt.']
lines+=["Am Baum den Haken anheben und Griff halten.",
        "Hier klemmt der Stab. Heb die Hand etwas an.",
        "Zum Apfel schauen, Haken anheben und Griff halten."]
lines += [
    "Das Seil läuft ab. Erst bei schlaffem Seil kurbeln.",
    "Der Eimer ist voll. Er kommt nach oben.",
    "Die Quelle läuft nach. Am Boden bleibt Schlamm.",
    "Ein Kupfereimer mit einem Fenster auf dem Kopf.",
    "Umgedreht passt das Fenster genau vor die Augen.",
    "Ein Schlauch mit Fischzeichen. Wo ist sein Gegenstück?",
    "Eine weitere Schuppe leuchtet auf.",
    "Vier Schuppen leuchten. Luft strömt in die Glocke.",
    "Ein Eisengewicht mit Öse für den Rucksack.",
    "Das Geschirr passt unserem Apfeldieb.",
    "Das Pferd geht zum Brunnen.",
    "Die Winde trägt gerade den Sitzgurt.",
    "Im Eimer ist ein Pferd eingeritzt. Darunter zwei Beine.",
    "Die Glocke schwimmt! Wir brauchen Ballast.",
    "Eisengewicht und Zugpferd müssen am Brunnen sein.",
    "Gurt eingehängt. Wer möchte tauchen? Mit Y wählen.",
    "Noch einmal greifen zum Abstieg. Zweimal klopfen zum Aufstieg.",
    "Eine rostige Scheibe. Was liegt unter der Kante?",
    "Der Schlamm wirbelt auf.",
    "Ein Schlüsselring unter dem Stein!",
    "Quer gedreht. Jetzt ziehen.",
    "Der Schlüssel! Zweimal an die Glocke klopfen.",
    "Ein Schlag. Noch einmal!",
    "Zwei Schläge. Das Seil strafft sich.",
    "Schlüssel geborgen. Hängt den Eimer wieder ein.",
    "Wieder oben. Noch einmal versuchen?",
    "Adelheid! Alle sicher zurück zum Brunnenrand.",
    "Ich pumpe Luft. Mit Y zur nächsten Aufgabe.",
    "Ich führe das Pferd. Mit Y zur nächsten Aufgabe.",
    "Eimer eingehängt. Das Pferd geht zurück zum Stall.",
    "Der Eimer hängt wieder. Wasser gibt es an der Kurbel.",
    "Zum Auftauchen zur Seite sehen und zweimal greifen.",
    "Diesmal gehört dir der ganze Apfel."
]
lines.append("Zum Einstieg von der Torseite über den Brunnen schauen.")
lines += ["Apfel in der Hand.", "Erst die Brücke senken. X oder B verstaut den Stab."]
from storybook import pages,base
assert len(lines)==base
from inventory import labels,items
lines.extend(pages+labels)
def captions(apk):
    apk.writestr('assets/entry.dat','\n'.join(lines).encode('utf-8'))
    import io
    for i,line in enumerate(lines):
        im=Image.new('RGBA',(768,154))
        draw=ImageDraw.Draw(im)
        draw.rounded_rectangle((7,29,761,125),18,fill='#1d211eed',outline='#cfae73',width=2)
        if i>=base+len(pages) and i<base+len(pages)+len(items):
            name=line.split("     ")[0]
            draw.rounded_rectangle((7,6,761,148),20,fill='#1d211efa',outline='#cfae73',width=3)
            draw.text((384,49),name,anchor='mm',font=ImageFont.truetype('georgiab.ttf',34),fill='#fff4d6')
            draw.text((384,105),"X / B  weiter        Griff  wählen",anchor='mm',font=ImageFont.truetype('georgia.ttf',30),fill='#ebd098')
            line=''
        for size in range(34,20,-1):
            font=ImageFont.truetype('georgia.ttf',size)
            if draw.textlength(line,font=font)<714:break
        draw.text((384,76),line,font=font,fill='#fff8e6',anchor='mm')
        buf=io.BytesIO()
        if i>=base:im=im.resize((512,103),Image.Resampling.LANCZOS)
        im.save(buf,'PNG')
        apk.writestr('assets/entry%d.png'%i,buf.getvalue())
