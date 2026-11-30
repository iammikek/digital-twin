<!-- Source: PHP Documentation, php/doc-en, reference/openal/functions/openal-listener-set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openal_listener_set

Set a listener property

# Description

    bool openal_listener_set(int $property, mixed $setting)

# Parameters

`property`  
Property to set, one of: `AL_GAIN` (float), `AL_POSITION` (array(float,float,float)), `AL_VELOCITY` (array(float,float,float)) `AL_ORIENTATION` (array(float,float,float)).

`setting`  
Value to set, either float, or an array of floats as appropriate.

# Return Values

# See Also

openal_listener_get
