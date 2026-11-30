<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimageartifact.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageArtifact

Get image artifact

# Description

    string Imagick::getImageArtifact(string $artifact)

Gets an artifact associated with the image. The difference between image properties and image artifacts is that properties are public and artifacts are private.

# Parameters

`artifact`  
The name of the artifact

# Return Values

Returns the artifact value on success.

# Errors/Exceptions

# See Also

`Imagick::setImageArtifact`, `Imagick::deleteImageArtifact`
