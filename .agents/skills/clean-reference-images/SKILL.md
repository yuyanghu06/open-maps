---
name: clean-reference-images
description: Generate and correct straight-on building color views. Use photos and architectural guides to produce realistic wall and roof images with neutral lighting and verified opening layouts.
---

# Generate building views from reference photos

## 1. Make the guides

Start with reusable photos from several angles. Save the originals and source IDs. Straighten the photos into one guide per photographed wall by matching known corners, cornices, and other landmarks. Use separate guides for the two faces in a corner photo. For the roof, align an overhead photo to the footprint and mark the visible roof edges and raised features.

Before generating, mark the supported area and any gaps. Record the expected window openings from the real photos, row by row and in order. Mark their positions against piers, corners, cornices, and doors. Record differences in spacing, shape, or size. For photo-derived views, request photographed surfaces only. Mask any unphotographed or obscured areas on partial guides and carry those masks through to the outputs.

## 2. Generate the front, sides, and roof

Use the configured image editor to regenerate **one complete straight-on color view per supported wall**, even when the source photos are oblique. That includes the front, sides, and rear wherever photos support them. For the roof, request **one straight-down color view** when there is a usable overhead photo. Feed the straightened or overhead guide first and attach supporting original photos in a known order. Say what each image shows. Use the guide to set the view, outline, proportions, and feature layout. Save the generated images separately from the source photos.

Give the entire set the same neutral lighting and white balance. Keep the actual material colors, such as pale stone and dark slate. Remove warm or cool casts, harsh shadows, window glare, strong distracting reflections, flags, banners, temporary signs, and street clutter. Preserve believable variation in materials and glazing. Preserve window frames and pane divisions, doors, permanent signage, and architectural trim. A repair behind a flag or reflection needs a real photo of the same area. Carry unsupported pixels through as a mask.

Example prompt for one wall:

> Generate a complete straight-on color image of this facade. Image 1 is the aligned guide. Images 2 and 3 show the same wall from different angles. Follow the guide's outline, floors, window count and positions, door placement, and roof edge. Use the same neutral diffuse lighting and white balance as the other walls. Keep the real material colors. Remove hanging banners, temporary signs, and strong distracting reflections in the glass. Use the supporting photo of each area for details hidden in the guide. Leave any unsupported areas masked. Return one view facing the wall squarely.

For the roof, specify a straight-down camera and keep the aerial guide's orientation, crop, roof outline, and positions of visible features.

### Send the guides to the image model

Use a connected editor that accepts multiple images, or the provider and model selected for the run. Check its limits and any required permission to send files. Attach image contents using the provider's supported local files, multipart request, image bytes, or uploaded file IDs. Send the prompt, ordered inputs, supported output settings, and any supported same-size mask. A path or URL written in the prompt alone does not attach an image. Save the returned image and verify it opens at the expected size.

Read the configured provider's key from the environment of the process making the request. Common names are `OPENAI_API_KEY` and `GEMINI_API_KEY`. Check for presence without printing it. If missing, use the project's hidden local input when installed or have the contributor set the variable locally. Keep keys out of prompts, command arguments, and saved files. If no authorized editor is available, hand off the photo guides and flag the generated views as pending. [OpenAI edit request](https://developers.openai.com/api/reference/resources/images/methods/edit) · [Gemini image editing](https://ai.google.dev/gemini-api/docs/image-generation) · [Gemini API keys](https://ai.google.dev/gemini-api/docs/api-key)

## 3. Finish visible appearance across coverage gaps

Preserve the original photo mask as an evidence record. Prepare a separate, continuously finished color view where plans, other views, or measured repetition on the same building support the missing appearance. Continue whole openings and materials to their physical edges. Check joins and corners at map distance. If the evidence leaves a visible exterior feature unresolved, mark the handoff as a draft and describe the reference needed. Never present reconstructed color as photographed.

### Turn sketches and mockups into realistic building images

If you use a sketch, architectural mockup, rendering, or simplified model to lay out a face, save it as a layout guide. Then run a separate pass with the configured image editor to generate a realistic color view before handing the image to depth fitting or modeling. Attach the guide for shape, perspective, and opening placement. Attach reusable photos of the same building for material, surface detail, glazing, and neutral lighting wherever available.

Ask the editor to preserve the measured outline, window positions, and permanent features while replacing drawn lines, flat colors, and repeated appearance with believable real materials. Check the result against both the guide and the photos. Verify the layout again after generating the realistic finish. Fix any view that still looks like an illustration or a game asset at the intended scale. Keep the guide and the final image separately, and mark where appearance was reconstructed. If the references cannot support a believable finish, record the gap and leave that view unapproved.

## 4. Check, fix, and hand off

On every generation, align the result back to its photo guide and compare it against the originals. Check each window row for count, left-to-right order, center positions, spacing, and alignment with adjacent rows and stone piers. Use an overlay where possible to catch shifted openings even when the count matches. Check doors, permanent signs, roof edges, and visible roof features against the same evidence.

If openings are missing, duplicated, or shifted, fix the affected region and rerun the check before accepting it. For a long wall that keeps losing windows, split the guide at recognizable stone piers or other fixed landmarks. Give each section overlapping source photos and the expected openings for its crop. Generate the sections, align and join them at the landmarks, then recheck every row across the full wall, including the joins. Compare all accepted views side by side. Correct any remaining color cast or lighting difference and recheck the layout after relighting. Keep trying while the photos support a correction. Mark any unresolved section and hand off only verified areas.

At 115 Fifth Avenue, East 19th was regenerated in three sections, joined at the stone piers, and checked for **39 openings in each upper row**. Broadway needed a second lighting pass to remove its warm cast. The roof used NYC's overhead photo for color and laser survey data for measured heights. Dormer rims and window recesses used photo-guided depth estimates. [115 Fifth Avenue walkthrough](../../../proofs/115-fifth-avenue/orthographic-restart/info.md)

Hand off the accepted generated color images, guides, original photo paths and source IDs, masks, window checks, and remaining coverage gaps. Include any known crop, matching corners, footprint, scale, and surveyed heights. Label generated color as derived from the photos.

When at least one generated view passes the checks, end the report with `next_agent: building-depth`. The coordinator continues with the [building-depth role](../../roles/building-depth.md), the handoff files, and a dedicated output folder. For an explicitly color-only run or a handoff with no accepted generated views, report `next_agent: none`. [Depth-map skill](../build-building-depth-maps/SKILL.md)

Render any extra splat training angles from known cameras on the shared geometry. Crop, mask, or skip portions that would reveal unphotographed details.
