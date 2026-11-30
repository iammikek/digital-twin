<!-- Source: PHP Documentation, php/doc-en, reference/openal/functions/openal-context-create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openal_context_create

Create an audio processing context

# Description

    resource openal_context_create(resource $device)

# Parameters

`device`  
An [Open AL(Device)](#openal.resources) resource (previously created by `openal_device_open`).

# Return Values

Returns an [Open AL(Context)](#openal.resources) resource on success or `false` on failure.

# See Also

openal_device_open

openal_context_destroy
