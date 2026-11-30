<!-- Source: PHP Documentation, php/doc-en, reference/image/constants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Predefined Constants

`GD_VERSION` (`string`)  
The GD version PHP was compiled against.

`GD_MAJOR_VERSION` (`int`)  
The GD major version PHP was compiled against.

`GD_MINOR_VERSION` (`int`)  
The GD minor version PHP was compiled against.

`GD_RELEASE_VERSION` (`int`)  
The GD release version PHP was compiled against.

`GD_EXTRA_VERSION` (`string`)  
The GD "extra" version (beta/rc..) PHP was compiled against.

`GD_BUNDLED` (`int`)  
When the bundled version of GD is used this is 1 otherwise its set to 0.

`IMG_AVIF` (`int`)  
(Available as of PHP 8.1.0)

`IMG_BMP` (`int`)  

`IMG_GIF` (`int`)  

`IMG_JPG` (`int`)  

`IMG_JPEG` (`int`)  
> [!NOTE]
> This constant has the same value as `IMG_JPG`

`IMG_PNG` (`int`)  

`IMG_TGA` (`int`)  
(Available as of PHP 7.4.0)

`IMG_WBMP` (`int`)  

`IMG_XPM` (`int`)  

`IMG_WEBP` (`int`)  
(Available as of PHP 7.0.10)

`IMG_WEBP_LOSSLESS` (`int`)  
(Available as of PHP 8.1.0)

`IMG_COLOR_TILED` (`int`)  

`IMG_COLOR_STYLED` (`int`)  

`IMG_COLOR_BRUSHED` (`int`)  

`IMG_COLOR_STYLEDBRUSHED` (`int`)  

`IMG_COLOR_TRANSPARENT` (`int`)  

`IMG_AFFINE_TRANSLATE` (`int`)  

`IMG_AFFINE_SCALE` (`int`)  

`IMG_AFFINE_ROTATE` (`int`)  

`IMG_AFFINE_SHEAR_HORIZONTAL` (`int`)  

`IMG_AFFINE_SHEAR_VERTICAL` (`int`)  

`IMG_ARC_ROUNDED` (`int`)  
> [!NOTE]
> This constant has the same value as `IMG_ARC_PIE`

`IMG_ARC_PIE` (`int`)  

`IMG_ARC_CHORD` (`int`)  

`IMG_ARC_NOFILL` (`int`)  

`IMG_ARC_EDGED` (`int`)  

`IMG_GD2_RAW` (`int`)  

`IMG_GD2_COMPRESSED` (`int`)  

`IMG_EFFECT_REPLACE` (`int`)  

`IMG_EFFECT_ALPHABLEND` (`int`)  

`IMG_EFFECT_NORMAL` (`int`)  

`IMG_EFFECT_OVERLAY` (`int`)  

`IMG_EFFECT_MULTIPLY` (`int`)  

`IMG_FILTER_NEGATE` (`int`)  

`IMG_FILTER_GRAYSCALE` (`int`)  

`IMG_FILTER_BRIGHTNESS` (`int`)  

`IMG_FILTER_CONTRAST` (`int`)  

`IMG_FILTER_COLORIZE` (`int`)  

`IMG_FILTER_EDGEDETECT` (`int`)  

`IMG_FILTER_GAUSSIAN_BLUR` (`int`)  

`IMG_FILTER_SELECTIVE_BLUR` (`int`)  

`IMG_FILTER_EMBOSS` (`int`)  

`IMG_FILTER_MEAN_REMOVAL` (`int`)  

`IMG_FILTER_SMOOTH` (`int`)  

`IMG_FILTER_PIXELATE` (`int`)  

`IMG_FILTER_SCATTER` (`int`)  
(Available as of PHP 7.4.0)

`IMAGETYPE_GIF` (`int`)  

`IMAGETYPE_JPEG` (`int`)  

`IMAGETYPE_JPEG2000` (`int`)  

`IMAGETYPE_PNG` (`int`)  

`IMAGETYPE_SWF` (`int`)  

`IMAGETYPE_PSD` (`int`)  

`IMAGETYPE_BMP` (`int`)  

`IMAGETYPE_WBMP` (`int`)  

`IMAGETYPE_XBM` (`int`)  

`IMAGETYPE_TIFF_II` (`int`)  

`IMAGETYPE_TIFF_MM` (`int`)  

`IMAGETYPE_IFF` (`int`)  

`IMAGETYPE_JB2` (`int`)  

`IMAGETYPE_JPC` (`int`)  

`IMAGETYPE_JP2` (`int`)  

`IMAGETYPE_JPX` (`int`)  

`IMAGETYPE_SWC` (`int`)  

`IMAGETYPE_ICO` (`int`)  

`IMAGETYPE_WEBP` (`int`)  
(Available as of PHP 7.1.0)

`IMAGETYPE_AVIF` (`int`)  
(Available as of PHP 8.1.0)

`IMAGETYPE_HEIF` (`int`)  
(Available as of PHP 8.5.0)

`IMAGETYPE_SVG` (`int`)  
(Available as of PHP 8.5.0, only if the [libxml](#book.libxml) extension is loaded)

`IMAGETYPE_UNKNOWN` (`int`)  

`IMAGETYPE_COUNT` (`int`)  
The number of image type constants (including the "unknown" type) supported by the `image_type_to_mime_type` and `image_type_to_extension` functions

`PNG_NO_FILTER` (`int`)  

`PNG_FILTER_NONE` (`int`)  

`PNG_FILTER_SUB` (`int`)  

`PNG_FILTER_UP` (`int`)  

`PNG_FILTER_AVG` (`int`)  

`PNG_FILTER_PAETH` (`int`)  

`PNG_ALL_FILTERS` (`int`)  

`IMG_FLIP_VERTICAL` (`int`)  

`IMG_FLIP_HORIZONTAL` (`int`)  

`IMG_FLIP_BOTH` (`int`)  

`IMG_BELL` (`int`)  

`IMG_BESSEL` (`int`)  

`IMG_BILINEAR_FIXED` (`int`)  

`IMG_BICUBIC` (`int`)  

`IMG_BICUBIC_FIXED` (`int`)  

`IMG_BLACKMAN` (`int`)  

`IMG_BOX` (`int`)  

`IMG_BSPLINE` (`int`)  

`IMG_CATMULLROM` (`int`)  

`IMG_GAUSSIAN` (`int`)  

`IMG_GENERALIZED_CUBIC` (`int`)  

`IMG_HERMITE` (`int`)  

`IMG_HAMMING` (`int`)  

`IMG_HANNING` (`int`)  

`IMG_MITCHELL` (`int`)  

`IMG_POWER` (`int`)  

`IMG_QUADRATIC` (`int`)  

`IMG_SINC` (`int`)  

`IMG_NEAREST_NEIGHBOUR` (`int`)  

`IMG_WEIGHTED4` (`int`)  

`IMG_TRIANGLE` (`int`)  

`IMG_CROP_BLACK` (`int`)  
Crops out a black background.

`IMG_CROP_DEFAULT` (`int`)  
Same as `IMG_CROP_TRANSPARENT`. Before PHP 7.4.0, the bundled libgd fell back to `IMG_CROP_SIDES`, if the image had no transparent color.

`IMG_CROP_SIDES` (`int`)  
Uses the 4 corners of the image to attempt to detect the background to crop.

`IMG_CROP_THRESHOLD` (`int`)  
Crops an image using the given `threshold` and `color`.

`IMG_CROP_TRANSPARENT` (`int`)  
Crops out a transparent background.

`IMG_CROP_WHITE` (`int`)  
Crops out a white background.
