<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/clipimagepath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::clipImagePath

Clips along the named paths from the 8BIM profile, if present

# Description

    void Imagick::clipImagePath(string $pathname, string $inside)

Clips along the named paths from the 8BIM profile, if present. Later operations take effect inside the path. Id may be a number if preceded with \#, to work on a numbered path, e.g., "#1" to use the first path.

# Parameters

`pathname`  

`inside`  

# Return Values
