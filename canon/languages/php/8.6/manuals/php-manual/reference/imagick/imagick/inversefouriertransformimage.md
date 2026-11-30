<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/inversefouriertransformimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::inverseFourierTransformImage

Implements the inverse discrete Fourier transform (DFT)

# Description

    bool Imagick::inverseFourierTransformImage(Imagick $complement, bool $magnitude)

Implements the inverse discrete Fourier transform (DFT) of the image either as a magnitude / phase or real / imaginary image pair.

# Parameters

`complement`  
The second image to combine with this one to form either the magnitude / phase or real / imaginary image pair.

`magnitude`  
If true, combine as magnitude / phase pair otherwise a real / imaginary image pair.

# Return Values
