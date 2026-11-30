<!-- Source: PHP Documentation, php/doc-en, reference/openal/functions/openal-buffer-get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openal_buffer_get

Retrieve an OpenAL buffer property

# Description

    int openal_buffer_get(resource $buffer, int $property)

# Parameters

`buffer`  
An [Open AL(Buffer)](#openal.resources) resource (previously created by `openal_buffer_create`).

`property`  
Specific property, one of: `AL_FREQUENCY`, `AL_BITS`, `AL_CHANNELS` `AL_SIZE`.

# Return Values

Returns an integer value appropriate to the `property` requested.

# See Also

openal_buffer_create
