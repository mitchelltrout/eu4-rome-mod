#!/usr/bin/env bash
#
# build-flags.sh - deterministically build all 12 new-tag flags as EU4 TGAs.
#
#   Roman tags (MAX/BTA/RMW red, BAT/GEA/RME purple): coloured field + the gold
#     aquila emblem (art/aquila_emblem.png, from gen-flags-comfyui.py) composited
#     on, with tier ornament (border / +laurel / +rays+crown). If the emblem is
#     missing, the field + ornament are still built (re-run after adding it).
#   Duchy tags (YRK/LNC/MRC/NBR/WSX/ANG): historic heraldry, pure ImageMagick.
#
# Output: mod/two_romes/gfx/flags/<TAG>.tga (128x128, 24-bit uncompressed, TopLeft)
#         + dist/flags-preview.png montage.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FLAGS="$ROOT/mod/two_romes/gfx/flags"
EMBLEM="$ROOT/art/aquila_emblem.png"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

command -v convert >/dev/null || { echo "ImageMagick 'convert' required" >&2; exit 1; }
mkdir -p "$FLAGS" "$ROOT/dist"

S=256                       # build size; downscaled to 128 for crisp edges
GOLD="#d8b64a"
AZURE="#1f4e8c"
RED="#b0302a"
WHITE="#f5f5f0"

# tga <src.png> <TAG>  ->  128x128 24-bit uncompressed TopLeft TGA (verified EU4 fmt)
tga() {
	convert "$1" -resize 128x128 -filter Lanczos -alpha off -type TrueColor \
		-compress none -define tga:image-origin=top-left "$FLAGS/$2.tga"
}

# roman <TAG> <r,g,b> <duchy|kingdom|empire>
roman() {
	local tag="$1" rgb="$2" tier="$3"
	local f="$TMP/$tag.png"
	convert -size ${S}x${S} "xc:rgb($rgb)" "$f"
	# soft dark medallion behind the emblem so the gold reads against the field
	convert "$f" \( -size ${S}x${S} radial-gradient:'#0000008c'-'#00000000' \) \
		-gravity center -compose over -composite "$f"
	if [ -f "$TMP/emblem_rgba.png" ]; then
		convert "$f" "$TMP/emblem_rgba.png" -gravity center -compose over -composite "$f"
	fi
	local a=( -compose over -fill none -stroke "$GOLD" )
	case "$tier" in
		duchy)
			a+=( -strokewidth 5 -draw "roundrectangle 10,10 245,245 8,8" ) ;;
		kingdom)
			a+=( -strokewidth 7 -draw "roundrectangle 9,9 246,246 9,9"
			     -strokewidth 3 -draw "roundrectangle 20,20 235,235 6,6" ) ;;
		empire)
			a+=( -strokewidth 10 -draw "roundrectangle 8,8 247,247 10,10"
			     -strokewidth 3 -draw "roundrectangle 20,20 235,235 6,6"
			     -stroke none -fill "$GOLD"
			     -draw "polygon 108,40 148,40 142,18 128,32 114,18"
			     -draw "rectangle 108,40 148,48" ) ;;
	esac
	convert "$f" "${a[@]}" "$TMP/${tag}_f.png"
	tga "$TMP/${tag}_f.png" "$tag"
}

echo "== Roman line (red = Mitchell, purple = Steve) =="
if [ -f "$EMBLEM" ]; then
	# prepare the gold aquila with a luminance alpha mask (once). Gold-tint gives
	# the metal colour; the mask (bright=eagle, dark=drop out) keeps the field
	# fully saturated and the eagle crisp instead of washed out.
	# smaller (132) so the emblem fits inside the in-game shield crop with margin
	convert "$EMBLEM" -trim +repage -resize 132x132 -colorspace Gray "$TMP/e_gray.png"
	# bright gold tint (grayscale x solid bright gold), contrast boosted
	convert "$TMP/e_gray.png" -level 10%,94% \( -clone 0 -fill '#f0cf5a' -colorize 100 \) \
		-compose multiply -composite "$TMP/e_gold.png"
	# near-binary opacity mask -> solid gold eagle (not translucent = not washed out)
	convert "$TMP/e_gray.png" -level 24%,76% "$TMP/e_mask.png"
	convert "$TMP/e_gold.png" "$TMP/e_mask.png" -alpha off \
		-compose CopyOpacity -composite "$TMP/e_rgba.png"
	# thin (1px) dark outline for clean separation from the coloured field
	convert "$TMP/e_mask.png" -morphology Dilate Disk:1 "$TMP/e_halo_mask.png"
	convert -size 132x132 "xc:#120a01" "$TMP/e_halo_mask.png" -alpha off \
		-compose CopyOpacity -composite "$TMP/e_halo.png"
	convert "$TMP/e_halo.png" "$TMP/e_rgba.png" -compose over -composite "$TMP/emblem_rgba.png"
else
	echo "  (art/aquila_emblem.png missing - building fields+ornaments only; re-run after adding it)"
fi
roman MAX "176,48,42"  duchy
roman BTA "150,34,34"  kingdom
roman RMW "122,26,30"  empire
roman BAT "138,74,160" duchy
roman GEA "112,52,148" kingdom
roman RME "88,34,120"  empire

echo "== British duchies (historic heraldry) =="
# York - white rose on azure
convert -size ${S}x${S} "xc:$AZURE" \
	-fill "$WHITE" -draw "circle 128,128 128,72" \
	-fill "$AZURE" -draw "circle 128,128 128,92" \
	-fill "$WHITE" -draw "circle 128,128 128,112" "$TMP/YRK.png"; tga "$TMP/YRK.png" YRK
# Lancaster - red rose on white
convert -size ${S}x${S} "xc:$WHITE" \
	-fill "$RED"   -draw "circle 128,128 128,72" \
	-fill "$WHITE" -draw "circle 128,128 128,92" \
	-fill "$RED"   -draw "circle 128,128 128,112" "$TMP/LNC.png"; tga "$TMP/LNC.png" LNC
# Mercia - gold saltire on azure
convert -size ${S}x${S} "xc:$AZURE" -stroke "$GOLD" -strokewidth 34 \
	-draw "line 0,0 255,255" -draw "line 255,0 0,255" "$TMP/MRC.png"; tga "$TMP/MRC.png" MRC
# Northumbria - 8 vertical stripes, red/gold
convert -size ${S}x${S} "xc:$RED" -fill "$GOLD" -stroke none \
	-draw "rectangle 32,0 63,255"   -draw "rectangle 96,0 127,255" \
	-draw "rectangle 160,0 191,255" -draw "rectangle 224,0 255,255" "$TMP/NBR.png"; tga "$TMP/NBR.png" NBR
# Wessex - red cross on gold (stand-in for the golden wyvern)
convert -size ${S}x${S} "xc:$GOLD" -fill "$RED" -stroke none \
	-draw "rectangle 106,0 149,255" -draw "rectangle 0,106 255,149" "$TMP/WSX.png"; tga "$TMP/WSX.png" WSX
# East Anglia - three gold crowns on azure
convert -size ${S}x${S} "xc:$AZURE" -fill "$GOLD" -stroke none \
	-draw "polygon 66,104 106,104 100,84 86,98 72,84"    -draw "rectangle 66,104 106,110" \
	-draw "polygon 150,104 190,104 184,84 170,98 156,84"  -draw "rectangle 150,104 190,110" \
	-draw "polygon 108,184 148,184 142,164 128,178 114,164" -draw "rectangle 108,184 148,190" \
	"$TMP/ANG.png"; tga "$TMP/ANG.png" ANG

echo "== montage =="
montage "$FLAGS"/{MAX,BTA,RMW,BAT,GEA,RME,YRK,LNC,MRC,NBR,WSX,ANG}.tga \
	-tile 6x2 -geometry 96x96+4+4 -background "#222222" \
	-title "Two Romes flags" "$ROOT/dist/flags-preview.png"
echo "Built 12 TGAs in $FLAGS ; preview: dist/flags-preview.png"