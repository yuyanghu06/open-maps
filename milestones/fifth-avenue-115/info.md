# 115 Fifth Avenue photo study

Test the Bobst workflow on a narrower, longer building with three street exposures and an ornate roof. Use licensed online photos and save local renders and an SPZ.

The [115 Fifth Avenue study](../../proofs/115-fifth-avenue/info.md) has a direct export and a Brush fit. Both reopen in SplatTransform and render from the same cameras. An independent visual reviewer accepted the direct model as a local preview. The East 19th Street wall and parts of the mansard show visible projection artifacts. The current Fifth Avenue entrance, roof deck, rear, public map placement, and sidewalk access remain unverified.

The [neutral follow-up](../../proofs/115-fifth-avenue/neutral/info.md) reduces the blue cast and improves the match between the sides. It adds 12 virtual training frames across two camera groups. The full AI candidate changed the building details and was excluded. The neutral local proof is complete.

The [texture and depth experiment](../../proofs/115-fifth-avenue/neutral/texture-preview/info.md) tests the generated East 19th wall, reduces Fifth Avenue glass reflections, and adds approximate window and trim depth. The image remakes some details, and the steepest oblique views show distortion. It is a separate local preview.

The [street-facing roof preview](../../proofs/115-fifth-avenue/neutral/texture-preview/roof-preview/info.md) adds 13 dormers with actual fronts, sides, and caps. It tests three standard angles relative to the East 19th roof face. The deck and rear are still outside the verified coverage.

The [connected roof relief](../../proofs/115-fifth-avenue/neutral/texture-preview/roof-relief/info.md) uses continuous slate surfaces after the separate dormer sides looked too boxy. It keeps earlier textures and tool inputs available for comparison.

The [roof evaluation](../../proofs/115-fifth-avenue/neutral/texture-preview/roof-relief/evaluation/info.md) failed the current roof as a 3D reconstruction. An overhead view shows the roof deck and rear are absent. Both corners have open texture seams. Further roof work should establish the larger roof volumes from elevated reference photos first.

The [elevated-reference rebuild](../../proofs/115-fifth-avenue/neutral/texture-preview/roof-rebuilt/info.md) uses the 2024 New York City aerial image and 2017 laser survey. It closes the main roof deck and both street corners and adds raised roof sections and the rear annex. Heights and materials remain approximate where the references leave gaps.

The user stopped the previous model iteration. The [straight-on restart](../../proofs/115-fifth-avenue/orthographic-restart/info.md) now has four wall drafts and an overhead roof, each with a matching depth image. This pass ends at image and depth review. Exact rear coverage and a clean East 19th mansard outline remain open.

The [local splat from the restart](../../proofs/115-fifth-avenue/orthographic-restart/splat/info.md) uses the revised color and depth pairs. Review confirmed visible window and stair depth, a cleaner roof, and better corner silhouettes. The full rear and tank remain unmodeled.

The [mansard detail pass](../../proofs/115-fifth-avenue/orthographic-restart/splat/roof-detail/info.md) adds the true distance map from the front, sharper projecting features, and supported smaller rooftop forms. The review accepted a local approximation.

The [all-angle visibility repair](../../proofs/115-fifth-avenue/orthographic-restart/splat/roof-detail/all-angle-review/info.md) closes the visible annex roof sightline. The evaluator reviewed four full orbits and eight targeted views. The rear remains partial coverage.
