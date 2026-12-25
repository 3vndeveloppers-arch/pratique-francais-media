# Render kit: app-style posts for Pratique Français (approved Dec 2026)

Setup: `pip install --break-system-packages cairocffi pillow numpy opencv-python-headless verbecc`; fonts Source Serif Pro and Inter; ffmpeg.
Run from a copy of this folder, outside the repo.

## Reel / Short / Story (1080x1920, 18 s)
0-2 s the app is opened from the home screen, then quiz on the app screen with countdown, answers, Progress screen, end card.

    python3 music.py 0 track0.wav        # also 2 and -3; vary between reels
    python3 -c "
    from reel import make
    make(dict(verb='finir',en='to finish',tense='Imparfait',day=None,lang='en',
      rows=[('je','finissais'),('tu','finissais'),('il / elle','finissait'),('nous','finissions'),('vous','finissiez'),('ils / elles','finissaient')]),
      'finir.mp4','track0.wav')"

`day` = challenge day number or None; `lang='fr'` for French-caption quiz rows. Pronouns as written in the caption, with ' / ' (e.g. 'que je', 'j’', 'qu’il / elle').
Look at a few frames first: `make(d,out,audio,stills=[3,11,13,17])` returns PIL images.

## Carousel (1080x1350)
`carousel.py` draws the base 4 slides (`save(S,prefix)`, S has level, verb, tense, en, fr, rows, ex, tip). Then:
`story(slide1, story.jpg)` FIRST, then `appslides.cover_pill(slide1)` and `appslides.app_slide(verb,tense,rows,slide4)` (overwrites the 'Save this post' slide).
Recaps: last slide is `appslides.recap_slide(number_of_verbs, out)`.

## Saturday long video (1920x1080)
`long.py` is the template (written for être: change the verb, tense table T, intro and outro texts); `music_long.py` makes its music.
Then add the app badge: `appslides.longv(video_with_audio.mp4, out.mp4)`.

Screen images in assets/ are real app screens; other verbs are redrawn on top in the app's design.

- Long YouTube videos: use long_app.py (phone frame layout), not long.py with a badge. For a new verb, add its forms, tips and examples there, and make the thumbnail with it.
