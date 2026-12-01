---
name: find-reusable-imagery
description: Find rights-cleared street and roof photos for an Open Maps address or cell. Verify coverage and send usable building photos to image cleanup through the orchestrator.
---

# Find reusable imagery

The researcher and orchestrator load this file explicitly for Open Maps research. Hand other roles the resulting photos, credits, and coverage report.

## Confirm the place

1. Start with the supplied address or cell boundary. Confirm the city, name, cross streets, and aliases against a city dataset, official venue page, or other primary record. Get the building footprint and source ID when available. A property can span several street addresses, and a similarly named neighboring building can be a different footprint. Treat a city roof height as a starting measurement. It may describe the highest part of a building with several rooflines.
2. For a cell, list buildings and the assigned road or environment features from the map source. Check the existing coverage index if it is available. Compare whole footprints with the cell boundary. Skip every building the boundary cuts through and record it separately from coverage gaps inside the cell.

## Find usable angles

1. Search the exact address and building name in Google Images and other image search tools. Repeat with the names on the other frontage, the cross street, and terms such as `corner`, `entrance`, `facade`, or the street name. Open promising results on their original pages. Exclude Google Maps and Street View pixels as reconstruction inputs.
2. Check Wikimedia Commons and Flickr for the confirmed name and aliases. On Commons, follow both the building category and its intersection or neighborhood categories. If exact-name results are sparse, search around the footprint using a geotagged photo map or Commons geographic search. A photo titled after the neighborhood may give a useful angle on an unnamed wall. Use geotags to find candidates and inspect the actual frame to confirm the subject.
3. Look for a sharp anchor photo with a readable building corner and both walls in frame. Then look for independently captured views of the same walls from the other end, across the street, and close up at street level. For an entrance, look for a view showing the door, sign or address, curb, and adjacent bays together. Compare stable features such as the number of window bays, roof ornaments, marks on masonry, and recurring storefront columns. Crops of one photo are one viewpoint. An image edit or a render supplies no additional camera evidence.
4. Open the full candidate images. Record which sides and height bands each photo shows, what is legible, and what is blocked or cropped. Pair overlapping images that share identifiable landmarks, and mark where a second image can replace an area hidden by a pole, car, tree, or scaffolding. Favor recent photos for doors, signs, and curb layout. Keep older photos dated and use them for features that contemporary evidence still supports. Date labels refer to capture where known.

## Find a roof reference

Check the city or regional open-data catalog for reusable aerial photographs, preferably an overhead image corrected to match map coordinates. Search by address and footprint. Verify the image shows the right roof and record what is visible, including separate roof sections and raised features. When possible, save the original or source tile and a crop aligned to the footprint. Record the source, reuse terms, capture date, orientation, and map bounds or pixel scale where known. Keep elevated or oblique photos as supporting references for roof edges and details.

Look for a published laser survey or other measured height source when available. Record it separately from the roof photo, including its date and any coverage gaps. Mark a missing or obstructed overhead view as a coverage gap.

## Verify rights and save the handoff

- Verify the reuse terms on the actual image's source page. Record the title, creator, source page, original file URL, license and version, license URL, and attribution. Note share-alike terms or potential conflicts that affect the intended package. Assets with unclear or incompatible permissions can appear as reference links in the report. Keep their pixels out of the input set.
- Save byte-for-byte originals in the assigned local evidence folder when available. Label a downloaded preview as a preview and record its dimensions. Keep the original and any review thumbnail as separate files.
- Give the orchestrator one row per photo or distinct capture. Include source and local path, exact subject, approximate viewing side, capture date or unknown, visible faces and height bands, sharpness, obstructions, overlapping photos or landmarks, and rights status. Summarize each required surface as usable, partial, or missing. Point to the best anchor and donor for each wall and include the roof crop and source information when available. Give a concrete camera location or view to collect for each important gap.

## Start image cleanup

When building research finishes with usable reference photos, the researcher ends its report with `next_agent: image-cleanup`. Include the local photo paths, coverage report, and any roof crop. Identify the walls and roof areas those photos support. Leave missing surfaces listed as gaps so they do not hold up cleanup of the covered surfaces.

The coordinator starts [image cleanup](../../roles/image-cleanup.md) as soon as it receives this handoff. Give the cleaner the evidence, supported surfaces, and an assigned output folder. A coordinator working alone can continue with the cleanup role instructions once the same evidence is ready. For an explicitly research-only request or a report with no usable photos, return the findings and any missing views with `next_agent: none`.

## Worked examples

- At **Bobst Library**, the southwest corner photo gave two visible walls and a traffic light across the south wall. A separate south elevation supplied a donor strip. The northwest view added north-side coverage, while the north entrance and east side still needed better views. [Original southwest photo](https://commons.wikimedia.org/wiki/File:Bobst_Library_-_48705212442.jpg) · [Bobst evidence and how it was used](../../../proofs/bobst-library/process/info.md)
- At **115 Fifth Avenue**, the city record linked the Fifth Avenue address to the former Arnold Constable store at 881–887 Broadway. Searching both addresses found photos from opposite ends of East 19th Street. A nearby Commons sequence filed under the neighborhood gave a closer view of the upper Fifth Avenue wall. A current Fifth Avenue entrance photo still needed verified reuse terms, so the report kept that gap visible. [City landmarks packet](https://www.nyc.gov/assets/lpc/downloads/pdf/presentation-materials/20240806/115-Fifth-Avenue.pdf) · [2012 Fifth Avenue angle](https://commons.wikimedia.org/wiki/File:Arnold_Constable_115_Fifth_Avenue.jpg) · [2023 nearby photo](https://commons.wikimedia.org/wiki/File:Flatiron_District_February_2023_035.jpg) · [2026 Broadway angle](https://commons.wikimedia.org/wiki/File:Arnold_Constable_%26_Company_(55633031912).jpg)
- The same building used a city overhead photo cropped to the roof footprint and a separate city laser survey for roof heights. [Roof guide and source credits](../../../proofs/115-fifth-avenue/orthographic-restart/info.md#source-credits)
