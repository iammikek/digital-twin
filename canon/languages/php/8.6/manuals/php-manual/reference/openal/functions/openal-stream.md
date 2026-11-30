<!-- Source: PHP Documentation, php/doc-en, reference/openal/functions/openal-stream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openal_stream

Begin streaming on a source

# Description

    resource openal_stream(resource $source, int $format, int $rate)

# Parameters

`source`  
An [Open AL(Source)](#openal.resources) resource (previously created by `openal_source_create`).

`format`  
Format of `data`, one of: `AL_FORMAT_MONO8`, `AL_FORMAT_MONO16`, `AL_FORMAT_STEREO8` `AL_FORMAT_STEREO16`

`rate`  
Frequency of data to stream given in Hz.

# Return Values

Returns a stream resource on success.

# See Also

openal_source_create

fwrite
