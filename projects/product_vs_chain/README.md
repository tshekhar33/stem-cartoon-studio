# Product rule vs chain rule (plan stage)

Working title: "Why Does the Product Rule Add but the Chain Rule Multiply?"

Status (23 Oct 2026): plan and script v2 written, waiting for the owner's approval and recording.
Nothing is rendered yet. The owner supplied a GPT-written package; the review and the stronger
version live in the Claude Doc "Product Rule vs Chain Rule: Review and Stronger Version"
(https://claude.ai/artifact/2RRFvcNMGh1f8XdReErVZK).

- `script_v2.txt` (current): narration for ElevenLabs, 4,379 characters, numbers spelled out,
  every spoken number checked by computation. Shared copy:
  `/mnt/project-files/product_vs_chain/script/product_vs_chain_script_v2.txt`.
- `script_v1.txt`: superseded. The owner said its opening (a bet on x^2 * x^3) is obvious to their
  viewers, who stay for things they don't know and leave when the screen shows what they know.
- Packaging for v2 (owner reports a CTR drop): title "The Product Rule Throws Away a Term. The
  Chain Rule Doesn't." with thumbnail D (dark: f'g + fg' with a red + f'g' flying out). Test &
  Compare set D, A, B; E (term struck out) dropped as unreadable at 160 px.
- `packaging/thumbnails.py`: ThumbA-C (v1 set, light) and ThumbD-E (v2 set, dark);
  `packaging/downsample.py` makes the A-C feed check. Render ThumbD/E with the same manim command and
  downsample with LANCZOS to 1280x720. Redraw from film frames once the film exists.

Story (v2): the exact change of a product has a third term, (df/dx)(dg/dx)*dx, which the product
rule drops; checked at x = 1, step 0.1 (2.1 + 3.31 + 0.6951 = 6.1051); the chain rule's exact
ratio form has no third term; the corner is that term (slope * slope * step^2); it returns doubled
in the second derivative (x^5 at 1: 20 = 2 + 12 + 6); the product rule built from two chain rules
via (f+g)^2 - (f-g)^2 = 4fg; logs make growth rates add; ends on the quotient rule's minus sign.

Overlap to respect: the integration-by-parts film (projects/integration_by_parts) already shows
the growing rectangle and its vanishing corner; this film names it as a callback.
