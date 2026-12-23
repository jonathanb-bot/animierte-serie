#!/bin/bash
# Filter gegen Flackern, der schnelle Bewegung in Ruhe lässt (23.12.). Gibt den ffmpeg-Filter aus: -filter_complex "[0:v]$(./filter.sh)[v]"
# tmedian=radius=1 nimmt je Bildpunkt den mittleren Wert aus 3 Bildern. Das hilft gegen flackernde Kanten, zerreißt aber dünne Linien
# (Gesicht, Hände) einer schnell bewegten Figur. Deshalb: Wo sich Vor- und Folgebild auch weichgezeichnet deutlich unterscheiden
# (= echte schnelle Bewegung, plus Rand), bleibt das Originalbild; überall sonst (Flackern, langsame Kamera) gilt der Median.
# Bildzahl bleibt gleich (erstes/letztes Bild werden verdoppelt).
G=${1:-34}   # Schwelle 0–255 (getestet 23.12.: 34 = ruhige Flächen so flackerfrei wie tmedian allein, Gesichter/Hände/Zähler bleiben ganz)
echo "format=gbrp,split[orig][p];[p]tpad=start=1:stop=1:start_mode=clone:stop_mode=clone,split=3[fa][fc][fm];[fm]tmedian=radius=1,setpts=PTS-STARTPTS[med];[fa]scale=iw/6:ih/6:flags=area,boxblur=2:1[fa1];[fc]trim=start_frame=2,setpts=PTS-STARTPTS,scale=iw/6:ih/6:flags=area,boxblur=2:1[fc1];[fa1][fc1]blend=all_mode=difference:shortest=1,format=gray,lutyuv=y='if(gt(val,$G),255,0)',dilation,dilation,dilation,dilation,boxblur=2:1,scale=iw*6:ih*6:flags=bilinear,format=gbrp[mk];[med][orig][mk]maskedmerge=planes=7,format=yuv420p"
