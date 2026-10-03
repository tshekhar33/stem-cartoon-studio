# Final QA report

Master: `../../renders/derivative_explained_cartoon_1080p.mp4`

- Full proof rendered at 480p30 and inspected as a whole-video contact sheet. A too-steep road and intermediate text overlap were corrected before the final render.
- Exact muxed master decoded without FFmpeg errors; H.264 video, AAC narration, 1920×1080, 30 fps, 900 frames, 30.000 seconds.
- Final mix measured −16.2 LUFS integrated and −1.5 dBFS true peak using `ebur128=peak=true`.
- Sampled master contact sheet and targeted tangent transition still show safe margins, persistent object identity, readable labels and no overlap in the resolved state.
- Geometry: moving point evaluates the displayed function; secant quotient converges to analytic derivative 0.2475 at t₀=0.15; tangent is drawn from that derivative.
- Captions delivered as a separate SRT. No subtitle stream is muxed into the master.
- Cover and SHA-256 checksum generated from the exact muxed master.

Limit: locally synthesized narration is intelligible but editorially less natural than a recorded voice. Audience retention cannot be evaluated before publication.
