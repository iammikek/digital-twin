<!-- Source: PHP Documentation, php/doc-en, reference/openal/functions/openal-buffer-data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openal_buffer_data

Load a buffer with data

# Description

    bool openal_buffer_data(resource $buffer, int $format, string $data, int $freq)

# Parameters

`buffer`  
An [Open AL(Buffer)](#openal.resources) resource (previously created by `openal_buffer_create`).

`format`  
Format of `data`, one of: `AL_FORMAT_MONO8`, `AL_FORMAT_MONO16`, `AL_FORMAT_STEREO8` `AL_FORMAT_STEREO16`

`data`  
Block of binary audio data in the `format` and `freq` specified.

`freq`  
Frequency of `data` given in Hz.

# Return Values

# See Also

openal_buffer_loadwav

openal_stream
