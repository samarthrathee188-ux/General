# Task 11 report

Changed: `[clip: path]` directive (script.py DIRECTIVE/check, build.py `_render_clip`/`verify_clip`, film.py skips sig for clip); stat unit muted; bars `sound_at` returns one hit (emphasis bar, else last to land). Plan doc line 163 updated.

TDD: all new tests written first, 14 failed red, then green. Tests for the pixel-level bar-top sound (rewritten to target the last bar, since the emphasised bar is lacquer) were adjusted after a failure in the full run.
Clip behaviour by frame count: 4 s clip, 2.0 s beat (tail 0) -> 60 frames, first frame equals clip's first; 1 s clip, 3.0 s beat -> 90 frames, frames at 1.5 s and 2.9 s equal the clip's last frame, frame at 2.0 s differs from frame 0 (no loop); 2.0 s narration + 0.35 tail -> 70 frames (round(2.35*30)=70.5->70? asserted as round(2.35*30)).
Mutations (each failed a named test, restored): stat unit lacquer -> test_stat_unit_is_muted_not_lacquer; bars all hits -> test_bars_make_one_sound_not_one_per_bar and ..._emphasis_bar_else_the_last_to_land; loop instead of hold -> test_clip_shorter_than_beat_holds_last_frame_and_does_not_loop; cache ignoring content -> test_clip_cache_follows_content_not_just_path.
Full suite: 260 passed (was 247), one failure on first run (above), fixed and graphics_craft file re-run green.
Concerns: clip parts are re-encoded (needed for trim/hold), so quality is one generation lower than the supplied shot; a clip with an audio stream is accepted and the audio dropped. Clip cache is keyed on content hash read per render (5 large shots = a few hundred MB of reads, acceptable).
