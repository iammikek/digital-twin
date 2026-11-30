<!-- Source: PHP Documentation, php/doc-en, reference/openal/functions/openal-listener-get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openal_listener_get

Retrieve a listener property

# Description

    mixed openal_listener_get(int $property)

# Parameters

`property`  
Property to retrieve, one of: `AL_GAIN` (float), `AL_POSITION` (array(float,float,float)), `AL_VELOCITY` (array(float,float,float)) `AL_ORIENTATION` (array(float,float,float)).

# Return Values

Returns a float or array of floats (as appropriate).

# See Also

openal_listener_set
