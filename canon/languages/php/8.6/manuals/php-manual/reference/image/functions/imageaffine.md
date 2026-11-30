<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imageaffine.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imageaffine

Return an image containing the affine transformed src image, using an optional clipping area

# Description

    GdImage imageaffine(GdImage $image, array $affine, [array $clip = null])

# Parameters

`affine`  
Array with keys 0 to 5.

`clip`  
Array with keys "x", "y", "width" and "height"; or `null`.

# Return Values

Return affined image object on success.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `clip` is now nullable. |
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |
