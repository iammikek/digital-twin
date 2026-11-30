<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getresourcelimit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getResourceLimit

Returns the specified resource limit

# Description

    int Imagick::getResourceLimit(int $type)

Returns the specified resource limit.

# Parameters

`type`  
One of the [resourcetype constants](#imagick.constants.resourcetypes).

# Return Values

Returns the specified resource limit. The unit depends on the type of the resource being limited.

# Errors/Exceptions

# See Also

Imagick::setResourceLimit
