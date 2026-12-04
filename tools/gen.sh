#!/bin/zsh
# 1案をcodex(ChatGPT画像生成)で描く: tools/gen.sh <番号> [追加指示]。案の中身は tools/concepts.tsv（3列目が「-」ならアイコンのみ案）
cd ~/mina-tekipaki-logo-01
n=$1; line=$(grep "^$n	" tools/concepts.tsv); word=$(echo $line|cut -f3); desc=$(echo $line|cut -f4)
CH="THE MASCOT (only when the DESIGN line describes a mascot pose): an ORIGINAL small helper character whose body is a white rounded-square shaped like a sticky note / task card, with a confident black outline, short stubby black arms and legs, two black dot eyes, and a bright red headband (hachimaki) tied around it with two tails that flutter. Brisk, capable and a bit cute. It must NOT resemble any existing anime, manga, game or brand character: not a soot sprite, no fur, no animal ears, no mouth-less ghost look."
if [ "$word" = "-" ]; then
LAY="Layout (two separate groups with lots of white space between them):
- TOP group: the mark alone, large and centered (app-icon size feeling). NO text at all.
- BOTTOM group, centered: the same mark simplified so it still reads at 16px (favicon version), no text."
else
LAY="Layout (two separate groups with lots of white space between them):
- TOP group: a horizontal logo lockup = the mark on the left and the wordmark on the right, in one line. The wordmark text must be exactly the four hiragana characters: $word  (て・き・ぱ・き — correct characters, ぱ must have the small circle handakuten, no extra or missing strokes, no other text).
- BOTTOM group, centered: the mark alone, simplified so it still reads at 16px (favicon version), no text."
fi
P="BRIEF: You are designing a logo for 'てきぱき' (Tekipaki = 'briskly, efficiently'), a personal task cockpit web app where one person sees every running job and request in one ledger and clears them quickly. The visual world of the app is a calm newspaper / proof-sheet look: warm paper, black ink, and a single red accent. Colors allowed: black #111111, red #D7261E, and white. NOTHING else (no other colors, no gradients). Flat vector style, clean confident shapes, no photo, no 3D, no drop shadows, no glossy AI-illustration look.
$CH
TASK: Use your built-in image generation tool to create ONE landscape image (pure white background, not transparent) and save it as gen/$n.png.
$LAY
No other text anywhere: no taglines, no labels, no captions, no numbers, no latin letters.
DESIGN: $desc
$2"
codex exec --skip-git-repo-check --sandbox workspace-write "$P" < /dev/null > gen/$n.log 2>&1
ls -la gen/$n.png
