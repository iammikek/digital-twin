<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setresourcelimit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setResourceLimit

Sets the limit for a particular resource

# Description

    bool Imagick::setResourceLimit(int $type, int $limit)

This method is used to modify the resource limits of the underlying ImageMagick library.

# Parameters

`type`  
Refer to the list of [resourcetype constants](#imagick.constants.resourcetypes).

`limit`  
One of the [resourcetype constants](#imagick.constants.resourcetypes). The unit depends on the type of the resource being limited.

# Return Values

# See Also

Imagick::getResourceLimit
