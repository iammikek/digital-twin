<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimageprofiles.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageProfiles

Returns the image profiles

# Description

    array Imagick::getImageProfiles([string $pattern = "*"], [bool $include_values = true])

Returns all associated profiles that match the pattern. If `false` is passed as second parameter only the profile names are returned.

# Parameters

`pattern`  
The pattern for profile names.

`include_values`  
Whether to return only profile names. If `false` then only profile names will be returned.

# Return Values

Returns an array containing the image profiles or profile names.
