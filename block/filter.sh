#!/bin/bash
# Filter gegen Flackern, der schnelle Bewegung in Ruhe lässt (23.12.). Gibt den ffmpeg-Filter aus: -filter_complex "[0:v]$(./filter.sh)[v]"
# tmedian=radius=1 nimmt je Bildpunkt den mittleren Wert aus 3 Bildern. Das hilft gegen flackernde Kanten, zerreißt aber schnell bewegte
# Figuren und löscht Dinge, die schnell vorbeifliegen. Deshalb bleibt das Originalbild (plus Rand), wo sich weichgezeichnet deutlich etwas tut:
#   G: Vor- und Folgebild unterscheiden sich (Figur, Kamerafahrt)   H: das Bild weicht von BEIDEN Nachbarn ab (fallender Stein: davor und danach nur Hintergrund)
# Überall sonst (Flackern dünner Kanten, langsame Kamera) gilt der Median. Bildzahl bleibt gleich. Getestet 23.12. an b22–b25:
# 34/20 = ruhige Szenen so flackerfrei wie vorher, nichts mehr zerrissen; G unter 30 lässt wieder Flackern durch.
G=${1:-34}; H=${2:-20}
L() { echo "lutrgb=r='if(gt(val,$1),255,0)':g='if(gt(val,$1),255,0)':b='if(gt(val,$1),255,0)'"; }
K="scale=iw/6:ih/6:flags=area,boxblur=2:1,format=gbrp"
echo "format=gbrp,split=3[orig][ob][p];[ob]$K,split[fb1][fb2];[p]tpad=start=1:stop=1:start_mode=clone:stop_mode=clone,split=3[fa][fc][fm];[fm]tmedian=radius=1,setpts=PTS-STARTPTS[med];[fa]$K,split[fa1][fa2];[fc]trim=start_frame=2,setpts=PTS-STARTPTS,$K,split[fc1][fc2];[fa1][fc1]blend=all_mode=difference:shortest=1,$(L $G)[d3];[fa2][fb1]blend=all_mode=difference:shortest=1[d1];[fc2][fb2]blend=all_mode=difference:shortest=1[d2];[d1][d2]blend=all_mode=darken,$(L $H)[d12];[d3][d12]blend=all_mode=lighten,format=gray,lutyuv=y='if(gt(val,20),255,0)',dilation,dilation,dilation,dilation,boxblur=2:1,scale=iw*6:ih*6:flags=bilinear,format=gbrp[mk];[med][orig][mk]maskedmerge=planes=7,format=yuv420p"
