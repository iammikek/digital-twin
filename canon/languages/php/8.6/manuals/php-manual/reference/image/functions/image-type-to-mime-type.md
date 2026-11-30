<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/image-type-to-mime-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

image_type_to_mime_type

Get Mime-Type for image-type returned by getimagesize, exif_read_data, exif_thumbnail, exif_imagetype

# Description

    string image_type_to_mime_type(int $image_type)

The `image_type_to_mime_type` function will determine the Mime-Type for an IMAGETYPE constant.

# Parameters

`image_type`  
One of the `IMAGETYPE_*` constants.

# Return Values

The returned values are as follows

| `image_type` | Returned value |
|----|----|
| `IMAGETYPE_GIF` | `image/gif` |
| `IMAGETYPE_JPEG` | `image/jpeg` |
| `IMAGETYPE_PNG` | `image/png` |
| `IMAGETYPE_SWF` | `application/x-shockwave-flash` |
| `IMAGETYPE_PSD` | `image/psd` |
| `IMAGETYPE_BMP` | `image/bmp` |
| `IMAGETYPE_TIFF_II` (intel byte order) | `image/tiff` |
| `IMAGETYPE_TIFF_MM` (motorola byte order) | `image/tiff` |
| `IMAGETYPE_JPC` | `application/octet-stream` |
| `IMAGETYPE_JP2` | `image/jp2` |
| `IMAGETYPE_JPX` | `application/octet-stream` |
| `IMAGETYPE_JB2` | `application/octet-stream` |
| `IMAGETYPE_SWC` | `application/x-shockwave-flash` |
| `IMAGETYPE_IFF` | `image/iff` |
| `IMAGETYPE_WBMP` | `image/vnd.wap.wbmp` |
| `IMAGETYPE_XBM` | `image/xbm` |
| `IMAGETYPE_ICO` | `image/vnd.microsoft.icon` |
| `IMAGETYPE_WEBP` | `image/webp` |
| `IMAGETYPE_AVIF` | `image/avif` |
| `IMAGETYPE_HEIF` | `image/heif` |
| `IMAGETYPE_SVG` (only if the [libxml](#book.libxml) extension is loaded) | `image/svg+xml` |

Returned values Constants

# Examples

<div class="example">

<div class="title">

`image_type_to_mime_type` example

</div>

```
<?php
header("Content-type: " . image_type_to_mime_type(IMAGETYPE_PNG));
?>

    
```

</div>

# Notes

# See Also

getimagesize

exif_imagetype

exif_read_data

exif_thumbnail
